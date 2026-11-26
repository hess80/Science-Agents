import shutil
import tempfile
import unittest
from pathlib import Path

from validate import ROOT, validate


class ValidateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for directory in ("agents", "skills"):
            shutil.copytree(ROOT / directory, self.root / directory)

    def test_existing_definitions_pass(self):
        self.assertEqual(validate(self.root), [])

    def test_missing_agent_and_section_fail(self):
        agent = self.root / "agents" / "scientific-architect-lead.agent.md"
        agent.write_text(agent.read_text().replace("## Inputs", "## Input"), encoding="utf-8")
        (self.root / "agents" / "workbench-and-ui-builder.agent.md").unlink()
        errors = validate(self.root)
        self.assertTrue(any("## Inputs" in error for error in errors))
        self.assertTrue(any("workbench-and-ui-builder.agent.md: missing file" in error for error in errors))

    def test_skill_frontmatter_and_name_are_checked(self):
        skill = self.root / "skills" / "core-domain" / "example" / "SKILL.md"
        skill.parent.mkdir()
        skill.write_text(
            (self.root / "skills" / "SKILL.md").read_text().replace(
                "name: skill-name", "name: wrong-name"
            ).replace("description: Replace", "description: \ndescription: Replace"),
            encoding="utf-8",
        )
        errors = validate(self.root)
        self.assertTrue(any("name must be 'example'" in error for error in errors))
        self.assertTrue(any("single-line" in error for error in errors))

    def test_agent_contract_sections_are_required(self):
        agent = self.root / "agents" / "scientific-architect-lead.agent.md"
        agent.write_text(
            agent.read_text().replace("## Skills", "## Skill").replace("## System prompt", "## Prompt"),
            encoding="utf-8",
        )
        errors = validate(self.root)
        self.assertTrue(any("## Skills" in error for error in errors))
        self.assertTrue(any("## System prompt" in error for error in errors))

    def test_skill_in_wrong_location_fails(self):
        skill = self.root / "skills" / "unknown" / "example" / "SKILL.md"
        skill.parent.mkdir(parents=True)
        shutil.copy(self.root / "skills" / "SKILL.md", skill)
        self.assertTrue(any("expected skills/<category>" in error for error in validate(self.root)))


if __name__ == "__main__":
    unittest.main()
