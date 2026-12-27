# Decision log

One line per round. Newest first. A round ends when a hypothesis or an eval run has a number.

| Date | Hypothesis / eval | Measured | Decision | Why |
|---|---|---|---|---|
| YYYY-MM-DD | #1 example | 22% faster (n=3) | continue | Between kill (10%) and pass (30%) lines; test with 3 more users |

Decisions: **continue** · **pivot** (change the idea, new hypothesis) · **kill** (stop; note what we learned) · **retire** (end a live product; note how users are moved off).

The number decides the line, but a person writes the decision. Judge a version on at least 3 runs before deciding. Note the golden set's status (`synthetic` or `expert-signed`) in the Measured column, so nobody mistakes a synthetic result for a validated one.

## Retired

Nothing retired yet. A kill decision moves the feature here, with its evidence.
