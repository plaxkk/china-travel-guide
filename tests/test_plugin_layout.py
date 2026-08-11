from __future__ import annotations

import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlparse


REPO_ROOT = Path(__file__).resolve().parents[1]
README_FILES = (
    "README.md",
    "README.zh-CN.md",
    "README.ko.md",
    "README.ru.md",
)
MARKDOWN_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")


class PluginLayoutTests(unittest.TestCase):
    def test_plugin_discovers_one_skill_and_document_links_resolve(self) -> None:
        manifest_path = REPO_ROOT / ".codex-plugin" / "plugin.json"
        self.assertTrue(manifest_path.is_file(), "missing plugin manifest")

        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual("china-travel-guide", manifest["name"])
        self.assertEqual("./skills/", manifest["skills"])

        skills_dir = (REPO_ROOT / manifest["skills"]).resolve()
        discovered = sorted(path.parent.name for path in skills_dir.glob("*/SKILL.md"))
        self.assertEqual(["china-travel-guide"], discovered)

        skill_text = (skills_dir / discovered[0] / "SKILL.md").read_text(encoding="utf-8")
        self.assertRegex(skill_text, r"(?m)^name: china-travel-guide$")
        self.assertFalse((REPO_ROOT / ".agents").exists())

        for readme_name in README_FILES:
            readme_path = REPO_ROOT / readme_name
            text = readme_path.read_text(encoding="utf-8")
            for raw_target in MARKDOWN_LINK.findall(text):
                parsed = urlparse(raw_target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                target = readme_path.parent / unquote(parsed.path)
                self.assertTrue(target.exists(), f"{readme_name}: broken link {raw_target}")


if __name__ == "__main__":
    unittest.main()
