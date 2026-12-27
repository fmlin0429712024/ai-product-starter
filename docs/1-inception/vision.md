# Vision

## What this is
A starter for building AI products the way a disciplined one-person company would: every product starts from the same proven base, so the twenty-first comes out as reliable as the first. Standardised, like a franchise's operations manual, and free to copy.

## The idea in one line
**Measure the idea quantitatively, then ship and run it reliably through its full life cycle, to retirement.**

- **PDLC** decides *whether* to build and keep building: hypotheses with pass and kill lines, evals, and a decision every round (continue · pivot · kill · retire).
- **SDLC** makes sure what gets built is built right: issues → PRs, CI, review, a human at every gate.
- **AI works in both:** inside the product (agents, skills) and inside the delivery loop (review, drafting, judging). Workflows decide *when*, skills decide *how*.

## Where this starts: the boundary
Every product begins in an **inner loop**: a dinner with a client, a talk with a subject-matter expert, meeting notes, recordings, background reading, a quick hello-world on a laptop. That loop is fast, informal and human, and it should stay that way. This template doesn't replace it and doesn't show it.

It starts at the moment that question arrives: *we have a spark and some notes. Then what?* From the first issue on, the **outer loop** takes over: hypotheses with numbers, PRs, CI, review, a human at every gate. Keep drafting locally as fast as you like; hand in through the pipeline.

So this is not a magic tool that makes you good on day one. It's the disciplined path from a promising idea to a product you can trust.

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
- **Done in this change:** the phase folders, the hypotheses file, the two-kinds-of-evals note, and the golden set's expert status, all taken from the MA bid pricing project.
- **Next:** fill the PDLC half further: an eval runner, the hypothesis → decision rhythm in code, and the eval gate in CI.
- **Later, if earned: two delivery packs, one CI.** Everything up to the merge is the same; only where the product goes differs. Pick one when a decision says it's time:
  - **Local pack** (skills / plugins on the user's machine): tag a version → CI tests and packages the plugin → GitHub Release. No infra. Proven first in MA bid pricing.
  - **Cloud pack** (from the scorecard): Terraform + CD dev → prod with sign-off, release QA, data contracts, ops checks.
  - It's usually one-way: local first, cloud once someone needs it in production. The scorecard itself began as local HTML shared with the team, and moved to cloud and CI/CD only when it had to be official. Record the move in `docs/decisions.md`.
- Reusable workflows shared from this repo instead of copied.

## For the next AI working here
Read `CLAUDE.md`, then this file. Change the template only when a real project shows the change is needed, and say which one.
