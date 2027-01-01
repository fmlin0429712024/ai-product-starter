# ai-product-starter

**An AI PDLC + SDLC starter: measure the idea quantitatively, then ship and run it reliably through its full life cycle, to retirement.**

A GitHub template repository. Click **Use this template**, run one setup script, and a new product starts with both loops in place:

- **PDLC — should we build this, and is it worth it?** Hypotheses with pass and kill lines, evals, a decision log.
- **SDLC — is it built right and reliably?** Issues → PRs, CI on every PR, an AI reviewer, a human merges.

Distilled from two working projects: [supplemental-benefits-scorecard](https://github.com/fmlin0429712024/supplemental-benefits-scorecard) (the SDLC, all the way to prod) and [ma-bid-pricing-agent](https://github.com/fmlin0429712024/ma-bid-pricing-agent) (an agentic product, PDLC-first).

## The two loops

```mermaid
flowchart LR
  subgraph PDLC["PDLC: measure the idea"]
    H["Hypothesis issue<br/>metric · pass line · kill line"] --> E["Evals<br/>scores per version"]
    E --> D{"Decision log<br/>continue · pivot · kill"}
  end
  subgraph SDLC["SDLC: ship it reliably"]
    I["Issue"] --> P["PR"] --> C["CI + AI review"] --> M["Human merge"]
  end
  D -->|continue| I
  M --> E
  D -->|kill| R["Retire"]
```

## What's inside

| Path | Loop | What it is |
|---|---|---|
| `.github/ISSUE_TEMPLATE/hypothesis.yml` | PDLC | One hypothesis: metric, pass line, kill line, cheapest test |
| `evals/` | PDLC | Versioned cases with expected results; scores kept per version |
| `plugin/` | product | The shipped product: skills, agents and scripts, as a Claude plugin (placeholder) |
| `domain/` | product | The project's own subject matter: brief, specs, business rules |
| `docs/1-inception/` | PDLC | Vision, PRD template, and the hypotheses file with pass and kill lines |
| `evals/judgment.yaml` | PDLC | Model-graded cases with a written rubric; run by hand, not in CI |
| `docs/3-evaluate/two-evals.md` | PDLC | Offline evals (known answers) and online evals (no answers yet) |
| `docs/decisions.md` | PDLC | One line per round: what we measured, and continue / pivot / kill |
| `.github/ISSUE_TEMPLATE/feature.yml`, `bug.yml` | SDLC | Why · What · Done when |
| `.github/workflows/ci.yml` | SDLC | Tests on every PR |
| `.github/workflows/ai-review.yml` | SDLC | AI reviewer, only when a PR has the `claude-review` label |
| `.claude/skills/pr-review/` | SDLC | The reviewer's judgment, as a skill |
| `CLAUDE.md` | both | House rules for AI assistants |
| `docs/README.md` | both | The phase map: which folder answers which question |
| `docs/switches.md` | both | Every manual trigger and what it costs |

**Workflows decide *when*, skills decide *how*.** Deterministic steps live in `.github/workflows/`; LLM judgment lives in `.claude/skills/`, each with a clear input → output, testable alone in chat before CI runs it.

## Start a new product

1. **Use this template** → name the repo, write its one-line description.
2. Clone it, then run `scripts/setup.sh` once. It creates the labels and lists the settings a template can't copy (secrets, Actions permissions, branch protection).
3. Put what the product is about in `domain/` (a brief is enough). Write the PRD in `docs/1-inception/prd.md`, from the first conversation: the story, and where AI makes the judgment call.
4. Replace the example in `docs/1-inception/hypotheses.yaml` with your first hypothesis. Its pass line must sit above its kill line.
5. Rename the `plugin/` placeholder to your product, and mark every golden set case in `evals/cases.yaml` as `synthetic`.
6. Open the first issue from the **Hypothesis** template, and link it to the hypothesis.

## Not included (yet)

Cloud deployment, release QA, data contracts and ops checks. See the scorecard for those; they get added to a product once a decision in `docs/decisions.md` says it's worth it.
