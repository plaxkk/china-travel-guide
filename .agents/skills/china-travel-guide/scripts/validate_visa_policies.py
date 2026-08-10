#!/usr/bin/env python3
"""Offline structural checks for data/visa-policies.json."""

from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "visa-policies.json"


def main() -> int:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    errors: list[str] = []

    def require(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    retrieved_at = date.fromisoformat(data["retrieved_at"])
    require(retrieved_at <= date.today(), "retrieved_at cannot be in the future")

    sources = data["sources"]
    for source_id, source in sources.items():
        source_date = date.fromisoformat(source["published_at"])
        require(source_date <= retrieved_at, f"{source_id}: published_at is later than retrieved_at")
        for field in ("url", "official_form_url"):
            if field not in source:
                continue
            parsed = urlparse(source[field])
            require(parsed.scheme == "https", f"{source_id}.{field}: HTTPS is required")
            require(
                parsed.hostname in {"en.nia.gov.cn", "s.nia.gov.cn"},
                f"{source_id}.{field}: URL is not on an approved NIA host",
            )

    country_sets = data["country_sets"]
    for set_id, country_set in country_sets.items():
        countries = country_set["countries"]
        require(
            country_set["declared_count"] == len(countries),
            f"{set_id}: declared_count does not match the country list",
        )
        names = [item["name"] if isinstance(item, dict) else item for item in countries]
        require(len(names) == len(set(names)), f"{set_id}: duplicate country name")
        codes = [item["code"] for item in countries if isinstance(item, dict)]
        require(len(codes) == len(set(codes)), f"{set_id}: duplicate country code")

    transit = data["policies"]["visa_free_transit_240_hour"]
    port_groups = transit["ports_and_permitted_areas"]
    ports = [port for group in port_groups for port in group["ports"]]
    require(
        transit["declared_port_count"] == len(ports),
        "visa_free_transit_240_hour: declared_port_count does not match the port list",
    )
    require(len(ports) == len(set(ports)), "visa_free_transit_240_hour: duplicate port")
    require(
        transit["declared_jurisdiction_count"] == len(port_groups),
        "visa_free_transit_240_hour: declared_jurisdiction_count does not match the jurisdiction list",
    )

    programs = data["policies"]["regional_visa_free"]["programs"]
    program_ids = [program["id"] for program in programs]
    require(len(program_ids) == len(set(program_ids)), "regional_visa_free: duplicate program id")

    def walk(value: Any, path: str = "root") -> None:
        if isinstance(value, dict):
            if "source_ids" in value:
                for source_id in value["source_ids"]:
                    require(source_id in sources, f"{path}: unknown source_id {source_id}")
            if "country_set" in value:
                require(value["country_set"] in country_sets, f"{path}: unknown country_set")
            if value.get("valid_until") is not None:
                try:
                    valid_until = date.fromisoformat(value["valid_until"])
                except (TypeError, ValueError):
                    require(False, f"{path}: valid_until must be an ISO date or null")
                else:
                    require(
                        valid_until >= max(retrieved_at, date.today()),
                        f"{path}: expired valid_until {valid_until.isoformat()}",
                    )
            for key, child in value.items():
                walk(child, f"{path}.{key}")
        elif isinstance(value, list):
            for index, child in enumerate(value):
                walk(child, f"{path}[{index}]")

    walk(data)

    raw = DATA_PATH.read_text(encoding="utf-8")
    for obsolete_key in ("visa_free_15_days", "transit_144h"):
        require(obsolete_key not in raw, f"obsolete key remains: {obsolete_key}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(
        "visa policy data is structurally valid: "
        f"{len(country_sets['unilateral_visa_free_30_day']['countries'])} unilateral countries, "
        f"{len(country_sets['transit_240_hour']['countries'])} transit countries, "
        f"{len(ports)} transit ports, {len(port_groups)} jurisdictions"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
