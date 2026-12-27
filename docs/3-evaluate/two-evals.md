# Two kinds of evals

**The difference is whether anyone knows the answer.** They share one body of knowledge and are two different skills.

| | Offline evals | Online evals |
|---|---|---|
| **When** | Before release, in place of QA | After release, for as long as it is used |
| **Cases** | The golden set | Real work, with no answer key |
| **What the golden set is for** | The answer key | Reference: similar past cases, never an identical one |
| **How it judges** | Compare with the answer | Compare with how similar cases were decided, and look for differences |
| **What it decides** | May this version ship? | What does the expert need to look at next? |

## The domain expert owns the ruler

The expert decides what counts as good. Evals only apply that decision at scale. So every golden set case carries one status:

- **`synthetic`**: written by us, not checked by an expert. Fine for building the product. Never presented as validated.
- **`expert-signed`**: checked and accepted by a named expert, with the date.

Until an expert is involved, the golden set is synthetic, and the decision log says so. When a real expert arrives, replace the synthetic cases. The process stays the same.

## Judges that can disagree

Where the outcome is known later, add a second judge: history. Where it is not, the expert's review is the only judge. Either way, a judge's reply that cannot be parsed counts as a fail.

## How online feeds offline

A correction from the expert is written up as a lesson. It does not change the method by itself. The expert accepts it, it joins the golden set as `expert-signed`, and the revised method must pass the offline exam without getting worse.

## Status

- **Offline:** the case format and the status labels are in `evals/cases.yaml`. The runner is not built yet.
- **Online:** not started. See [feedback after release](../5-operate/feedback.md).
