# Vision

## What this is
A starter for building AI products the way a disciplined one-person company would: every product starts from the same proven base, so the twenty-first comes out as reliable as the first. Standardised, like a franchise's operations manual, and free to copy.

## The idea in one line
**Measure the idea quantitatively, then ship and run it reliably through its full life cycle, to retirement.**

- **PDLC** decides *whether* to build and keep building: hypotheses with pass and kill lines, evals, and a decision every round (continue · pivot · kill · retire).
- **SDLC** makes sure what gets built is built right: issues → PRs, CI, review, a human at every gate.
- **AI works in both:** inside the product (agents, skills) and inside the delivery loop (review, drafting, judging). Workflows decide *when*, skills decide *how*.

## The family
| Repo | Role |
|---|---|
| [supplemental-benefits-scorecard](https://github.com/fmlin0429712024/supplemental-benefits-scorecard) | SDLC in full: an enterprise data product taken to production on GCP, with QA, data contracts and ops |
| [ma-bid-pricing-agent](https://github.com/fmlin0429712024/ma-bid-pricing-agent) | PDLC in practice: an agentic product delivered as skills, measured with evals |
| **ai-product-starter** (this) | What both have in common, distilled into a template for the next product |

The template is grown from real projects, not designed up front. What both use goes in; what only one needs stays there until a second project needs it too.

## Principles
1. **Small and textbook.** Mainstream GitHub practice, kept small. Few switches.
2. **Numbers decide.** No feature without a hypothesis; no hypothesis without a kill line.
3. **Humans hold the gates.** AI drafts, builds and judges; a person merges, approves and decides.
4. **Light first, heavy when earned.** Cloud deploy, release QA, data contracts and ops come in when a decision says the product is worth it.

## Roadmap
- **v0.1 (now):** PDLC skeleton (hypothesis template, evals, decision log) + light SDLC (CI, AI review skill, house rules, setup script).
- **Next:** fill the PDLC half from what MA bid pricing actually uses: an eval runner, the hypothesis → decision rhythm, the eval-gate in CI.
- **Later, if earned:** an optional "production pack" from the scorecard (dev → prod deploy, release QA, data contracts, ops checks), and reusable workflows shared from this repo instead of copied.

## For the next AI working here
Read `CLAUDE.md`, then this file. Change the template only when a real project shows the change is needed, and say which one.
