#!/usr/bin/env python3
"""Validate the China travel skill's structure and high-risk invariants."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any


NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LOCAL_LINK_PATTERN = re.compile(r"\]\(([^)]+)\)")
RESOURCE_PATTERN = re.compile(r"\b(?:data|references|scripts)/[A-Za-z0-9_./-]+\.(?:json|md|py)\b")


def load_json(path: Path, errors: list[str]) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        errors.append(f"invalid JSON {path}: {error}")
        return None


def parse_frontmatter(text: str, errors: list[str]) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        errors.append("SKILL.md has no YAML frontmatter")
        return {}
    try:
        end = lines.index("---", 1)
    except ValueError:
        errors.append("SKILL.md frontmatter is not closed")
        return {}

    values: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip():
            continue
        if ":" not in line:
            errors.append(f"invalid frontmatter line: {line}")
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"\'')

    if set(values) != {"name", "description"}:
        errors.append("frontmatter keys must be exactly: name, description")
    return values


def walk_source_ids(value: Any, sources: dict[str, Any], errors: list[str], path: str) -> None:
    if isinstance(value, dict):
        if "source_ids" in value:
            for source_id in value["source_ids"]:
                if source_id not in sources:
                    errors.append(f"{path}: unknown source_id {source_id}")
        for key, child in value.items():
            walk_source_ids(child, sources, errors, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            walk_source_ids(child, sources, errors, f"{path}[{index}]")


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    skill_path = root / "SKILL.md"
    if not skill_path.is_file():
        return [f"missing required file: {skill_path}"]

    skill_text = skill_path.read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(skill_text, errors)
    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    if name and not NAME_PATTERN.fullmatch(name):
        errors.append("skill name must use lowercase letters, digits, and hyphens")
    if name and root.name != name:
        errors.append(f"skill folder name {root.name!r} does not match frontmatter name {name!r}")
    if description and not description.startswith("Use when"):
        errors.append("description must start with 'Use when'")
    if len(description) > 500:
        errors.append("description should be no longer than 500 characters")

    for target in LOCAL_LINK_PATTERN.findall(skill_text):
        target = target.strip().strip("<>").split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "#")):
            continue
        if not (root / target).exists():
            errors.append(f"missing local reference: {target}")

    for target in sorted(set(RESOURCE_PATTERN.findall(skill_text))):
        if not (root / target).exists():
            errors.append(f"missing referenced resource: {target}")

    stale_patterns = {
        r"Alipay\s+Tour\s+Pass\s*\(Recommended": "outdated Tour Pass recommendation",
        r"Collect\s+ticket\s+at\s+station": "outdated mandatory paper-ticket collection",
        r"English\s+available\s+in\s+major\s+cities": "unsupported English-service guarantee",
        r"references/emergency-contacts\.json": "obsolete emergency-contact path",
    }
    for pattern, message in stale_patterns.items():
        if re.search(pattern, skill_text, flags=re.IGNORECASE):
            errors.append(message)

    data_dir = root / "data"
    parsed: dict[str, Any] = {}
    for path in sorted(data_dir.glob("*.json")):
        parsed[path.name] = load_json(path, errors)

    routes = parsed.get("routes.json")
    if isinstance(routes, dict):
        banned_claims = (
            "Spirited Away real-world",
            "Asia's longest",
            "world's top 3",
            "World's largest",
            "world's most beautiful",
        )
        serialized_routes = json.dumps(routes, ensure_ascii=False).lower()
        for claim in banned_claims:
            if claim.lower() in serialized_routes:
                errors.append(f"unsupported route claim remains: {claim}")
        for route in routes.get("routes", []):
            days = sum(stop.get("days", 0) for stop in route.get("itinerary", []))
            recommended = route.get("duration", {}).get("recommended")
            if days != recommended:
                errors.append(
                    f"{route.get('id', '<unknown>')}: recommended duration {recommended} "
                    f"does not match itinerary days {days}"
                )

    phrases = parsed.get("phrases.json")
    if isinstance(phrases, dict):
        numbers = phrases.get("emergency", {}).get("emergency_numbers", [])
        if any(re.sub(r"\D", "", item.get("number", "")).endswith("12308") for item in numbers):
            errors.append("12308 must not appear as a foreign-traveler emergency number")

    emergency = parsed.get("emergency-contacts.json")
    if isinstance(emergency, dict):
        if "foreign_embassies" in emergency or "international_hospitals" in emergency:
            errors.append("dynamic embassy or hospital directories must not be stored")
        foreign_rule = emergency.get("consular_assistance", {}).get("foreign_traveler_in_china", {})
        if "12308" not in foreign_rule.get("prohibited_advice", ""):
            errors.append("foreign-traveler guidance must explicitly reject 12308")
        scope = emergency.get("consular_assistance", {}).get("china_12308_scope", {}).get("scope", "")
        if "Chinese citizens" not in scope:
            errors.append("12308 scope must identify Chinese citizens overseas")
        sources = emergency.get("sources", {})
        walk_source_ids(emergency, sources, errors, "emergency-contacts")

    cases_path = root / "tests" / "behavior-cases.json"
    cases_data = load_json(cases_path, errors) if cases_path.is_file() else None
    if not isinstance(cases_data, dict):
        errors.append("missing or invalid behavior-case inventory")
    else:
        cases = cases_data.get("cases", [])
        case_ids = [case.get("id") for case in cases]
        if len(cases) < 15:
            errors.append("behavior-case inventory must contain at least 15 cases")
        if len(case_ids) != len(set(case_ids)):
            errors.append("behavior-case ids must be unique")
        for case in cases:
            if not all(key in case for key in ("id", "area", "prompt", "expected")):
                errors.append("each behavior case requires id, area, prompt, and expected")

    visa_validator = root / "scripts" / "validate_visa_policies.py"
    if visa_validator.is_file():
        result = subprocess.run(
            [sys.executable, str(visa_validator)],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            errors.append("visa policy validation failed: " + (result.stderr or result.stdout).strip())
    else:
        errors.append("missing visa policy validator")

    return errors


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    errors = validate(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"skill validation passed: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
