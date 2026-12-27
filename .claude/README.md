# .claude/ - platform skills (how AI works on this repo)

Skills here are read automatically by Claude Code whenever it works in this repo: in your editor, or in CI through the Claude Code GitHub Action. They are **never shipped** to users.

| Skill | Used by |
|---|---|
| `pr-review` | `.github/workflows/ai-review.yml` (label `claude-review`), or a developer asking for a review |

The product's own skills live in `../plugin/`, and are shipped.

Each skill states its **Input** and **Output**. A new platform skill comes with the workflow that calls it.
