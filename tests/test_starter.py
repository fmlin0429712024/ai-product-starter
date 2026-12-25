"""Starter checks: the PDLC files are in place and readable. Replace or extend with your product's tests."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_eval_cases_have_ids_and_expectations():
    cases = yaml.safe_load((ROOT / "evals/cases.yaml").read_text())
    assert cases and all({"id", "given", "when", "then"} <= set(c) for c in cases)


def test_every_skill_has_a_description():
    for skill in (ROOT / ".claude/skills").glob("*/SKILL.md"):
        assert "description:" in skill.read_text(), skill
