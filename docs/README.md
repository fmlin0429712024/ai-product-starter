# The product, step by step

**Hypothesis, build, learn.** That is the product development life cycle (PDLC) in three beats.

How we work is here in `docs/`. What this project is about is in [`domain/`](../domain/README.md).

| Beat | What happens | Folders |
|---|---|---|
| **Hypothesis** | Write down what winning and losing look like, before the result | 1 Inception |
| **Build** | Make it, and ship it only when it passes the exam | 2 Build, 3 Evaluate, 4 Deliver |
| **Learn** | Expert corrections become the next exam. Continue, change course, or stop | 5 Operate |

The usual software life cycle (SDLC) asks *is it built right?* and lives inside the build beat. PDLC also asks *is it worth building?*

| Step | Question | Open this |
|---|---|---|
| **1. Inception** | Is it worth building, and what would change our mind? | [Vision](1-inception/vision.md), [PRD](1-inception/prd.md), [hypotheses](1-inception/hypotheses.yaml) |
| **2. Build** | Is each change built right? | [How we build](2-build/how-we-build.md); [switches](switches.md) |
| **3. Evaluate** | Is it good enough? | [Two kinds of evals](3-evaluate/two-evals.md), [golden set and scores](../evals/README.md), [judgment rubric](../evals/judgment.yaml) |
| **4. Deliver** | Can someone else install it? | [How we release](4-deliver/release.md) (not built yet) |
| **5. Operate** | What happens on cases we never wrote? | [Feedback after release](5-operate/feedback.md) |

After every round we write one line in the [decision log](decisions.md): continue, pivot or kill, with the number behind it.
