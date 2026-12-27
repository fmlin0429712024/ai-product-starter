# Evals

The product's quality, as a score you can track. Re-run after every change to a skill or prompt; a drop blocks the change like a failing test.

**Three layers, cheapest first:**
1. **Code-graded:** deterministic checks (does the number match, is the format right). Every change.
2. **Model-graded:** an LLM judge with a written rubric, for what code can't check. A bad judge reply is a fail, never a pass.
3. **Human-graded:** a real user rates a few outputs. Releases only; this is also validation feedback.

**Cases** live in `cases.yaml`: small (10–20), versioned, with a few hard edge cases. Record each run's score in `scores.csv` (version, date, layer, score).

**Who decides what good looks like:** the domain expert. Each case is `synthetic` until an expert accepts it, then `expert-signed`. Replacing synthetic cases with expert-signed ones does not change the process. See [two kinds of evals](../docs/3-evaluate/two-evals.md).
