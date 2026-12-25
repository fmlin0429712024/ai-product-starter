# Notes for AI assistants working on this repo

Start with `docs/vision.md`: what this template is for and how it grows.

**Two loops.** PDLC asks *is it worth building?* (hypotheses, evals, decisions). SDLC asks *is it built right?* (issues, PRs, CI, review). Don't build what no hypothesis asked for.

- **Small and textbook.** The mainstream approach, kept small. Fewer switches is better; every manual trigger is listed in `docs/switches.md`.
- **One issue = one PR.** A human merges. AI never merges or deploys.
- **Measure, then decide.** Every change to a skill or prompt re-runs `evals/`. A drop in score is a failing test. Each round ends with one line in `docs/decisions.md`.
- **Workflows vs skills.** `.github/workflows/` = deterministic orchestration (when, in what order). `.claude/skills/` = LLM judgment (how), each with a clear input → output. Scripts are plumbing only; no prompt text in workflows or scripts.
- **Ask before you assume** the next step should always happen: if skipping it could cause harm, it belongs in a workflow, not a skill.
- **Step back at every milestone.** When a milestone closes, propose one structural improvement unprompted.
- Synthetic data only, unless the owner says otherwise.
