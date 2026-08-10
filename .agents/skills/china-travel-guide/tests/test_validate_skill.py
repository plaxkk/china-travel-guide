from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = SKILL_ROOT / "scripts" / "validate_skill.py"


class SkillValidatorTests(unittest.TestCase):
    def run_validator(self, root: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(VALIDATOR), str(root)],
            capture_output=True,
            text=True,
            check=False,
        )

    def copy_skill(self) -> tuple[tempfile.TemporaryDirectory[str], Path]:
        temporary = tempfile.TemporaryDirectory()
        root = Path(temporary.name) / "china-travel-guide"
        shutil.copytree(SKILL_ROOT, root)
        return temporary, root

    def test_current_skill_is_valid(self) -> None:
        result = self.run_validator(SKILL_ROOT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_behavior_case_inventory_has_at_least_15_unique_cases(self) -> None:
        path = SKILL_ROOT / "tests" / "behavior-cases.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        case_ids = [case["id"] for case in data["cases"]]
        self.assertGreaterEqual(len(case_ids), 15)
        self.assertEqual(len(case_ids), len(set(case_ids)))

    def test_missing_local_reference_fails(self) -> None:
        temporary, root = self.copy_skill()
        self.addCleanup(temporary.cleanup)
        skill = root / "SKILL.md"
        skill.write_text(
            skill.read_text(encoding="utf-8")
            + "\nRead [missing reference](references/missing.md).\n",
            encoding="utf-8",
        )

        result = self.run_validator(root)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing local reference", result.stderr)

    def test_route_day_mismatch_fails(self) -> None:
        temporary, root = self.copy_skill()
        self.addCleanup(temporary.cleanup)
        path = root / "data" / "routes.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["routes"][0]["duration"]["recommended"] = 1
        path.write_text(json.dumps(data), encoding="utf-8")

        result = self.run_validator(root)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("recommended duration", result.stderr)

    def test_expired_visa_policy_fails(self) -> None:
        temporary, root = self.copy_skill()
        self.addCleanup(temporary.cleanup)
        path = root / "data" / "visa-policies.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["policies"]["unilateral_visa_free_30_day"]["valid_until"] = "2025-12-31"
        path.write_text(json.dumps(data), encoding="utf-8")

        result = self.run_validator(root)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("expired valid_until", result.stderr)

    def test_12308_as_foreign_traveler_contact_fails(self) -> None:
        temporary, root = self.copy_skill()
        self.addCleanup(temporary.cleanup)
        path = root / "data" / "phrases.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["emergency"]["emergency_numbers"].append(
            {"number": "12308", "service": "Foreign consular help", "when": "Foreign traveler in China"}
        )
        path.write_text(json.dumps(data), encoding="utf-8")

        result = self.run_validator(root)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("12308", result.stderr)

    def test_old_tour_pass_recommendation_fails(self) -> None:
        temporary, root = self.copy_skill()
        self.addCleanup(temporary.cleanup)
        skill = root / "SKILL.md"
        skill.write_text(
            skill.read_text(encoding="utf-8") + "\nAlipay Tour Pass (Recommended)\n",
            encoding="utf-8",
        )

        result = self.run_validator(root)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("outdated Tour Pass recommendation", result.stderr)

    def test_frontmatter_allows_only_name_and_description(self) -> None:
        temporary, root = self.copy_skill()
        self.addCleanup(temporary.cleanup)
        skill = root / "SKILL.md"
        skill.write_text(
            skill.read_text(encoding="utf-8").replace(
                "description: Use when", "version: 2.0.0\ndescription: Use when", 1
            ),
            encoding="utf-8",
        )

        result = self.run_validator(root)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("frontmatter keys", result.stderr)


if __name__ == "__main__":
    unittest.main()
