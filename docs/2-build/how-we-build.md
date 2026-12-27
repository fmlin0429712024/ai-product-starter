# How we build

**One issue, one branch, one PR.** AI writes the issue, the branch and the PR. A person merges. Nothing reaches `main` without a green CI.

| Step | What happens | Where |
|---|---|---|
| Issue | Says which hypothesis it serves and when it is done | [issue templates](../../.github/ISSUE_TEMPLATE/) |
| PR | Links the issue; a changed case in `evals/` is called out | GitHub |
| CI | Tests on every PR | [`ci.yml`](../../.github/workflows/ci.yml) |
| AI review | Only when the label `claude-review` is added; advisory, never blocks | [`ai-review.yml`](../../.github/workflows/ai-review.yml), [`pr-review`](../../.claude/skills/pr-review/SKILL.md) |
| Merge | By a person | GitHub |

**Agents decide, tools compute.** Any number a user sees comes from a script in `plugin/`, never from the model's arithmetic.

When the product grows an eval gate, CI will also run the code-graded cases before merge. Until then, the gate is a manual step (see [switches](../switches.md)).
