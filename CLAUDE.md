# Notes for AI assistants working on this repo

Start with `docs/1-inception/vision.md`: what this template is for and how it grows. The phase map is in `docs/README.md`. `docs/` is how we work; `domain/` is what this project is about.

**Two loops.** PDLC asks *is it worth building?* (hypotheses, evals, decisions). SDLC asks *is it built right?* (issues, PRs, CI, review). Don't build what no hypothesis asked for.

- **Small and textbook.** The mainstream approach, kept small. Fewer switches is better; every manual trigger is listed in `docs/switches.md`.
- **One issue = one PR.** A human merges. AI never merges or deploys.
- **Measure, then decide.** Every change to a skill or prompt re-runs `evals/`. A drop in score is a failing test. Each round ends with one line in `docs/decisions.md`.
- **The domain expert owns the ruler.** Golden set cases are `synthetic` until an expert accepts them, then `expert-signed`. Never present a synthetic result as validated. Keep the status visible in the decision log.
- **Workflows vs skills.** `.github/workflows/` = deterministic orchestration (when, in what order). `.claude/skills/` = LLM judgment (how), each with a clear input → output. Scripts are plumbing only; no prompt text in workflows or scripts.
- **Ask before you assume** the next step should always happen: if skipping it could cause harm, it belongs in a workflow, not a skill.
- **Step back at every milestone.** When a milestone closes, propose one structural improvement unprompted.
- **Agents decide, tools compute.** Any number a user sees comes from a script in `plugin/`, never from the model's arithmetic. Each skill states its Input and Output.
- **The plugin is the product.** `plugin/` is the only thing shipped. Evals, dev tools and platform skills (`.claude/`) never ship.
- Synthetic data only, unless the owner says otherwise.
