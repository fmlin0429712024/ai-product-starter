"""Starter checks: the PDLC files are in place and readable. Replace or extend with your product's tests."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_eval_cases_have_ids_and_expectations():
    cases = yaml.safe_load((ROOT / "evals/cases.yaml").read_text())
    assert cases and all({"id", "given", "when", "then"} <= set(c) for c in cases)


def test_eval_cases_carry_an_expert_status():
    cases = yaml.safe_load((ROOT / "evals/cases.yaml").read_text())
    assert all(c.get("status") in {"synthetic", "expert-signed"} for c in cases)


def test_hypotheses_have_pass_above_kill():
    data = yaml.safe_load((ROOT / "docs/1-inception/hypotheses.yaml").read_text())
    for h in data["hypotheses"]:
        assert {"id", "statement", "metric", "pass", "kill", "status"} <= set(h), h["id"]
        assert h["pass"] > h["kill"], h["id"]


def test_judgment_cases_have_ids_and_a_rubric():
    data = yaml.safe_load((ROOT / "evals/judgment.yaml").read_text())
    assert data["rubric"] and data["cases"]
    assert all("id" in c and "ask" in c for c in data["cases"])


def test_plugin_manifest_is_valid_json():
    import json

    manifest = json.loads((ROOT / "plugin/.claude-plugin/plugin.json").read_text())
    assert {"name", "version", "description"} <= set(manifest)


def test_every_skill_has_a_description():
    for skill in (ROOT / ".claude/skills").glob("*/SKILL.md"):
        assert "description:" in skill.read_text(), skill
