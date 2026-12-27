---
name: example-skill
description: One sentence on when to use this skill, and for whom. Replace this placeholder before the first release.
---

# Example skill

**Input:** what the user brings, in one line.
**Output:** what the user gets back, in one line.

1. **Restate the ask** in one line, so the user can correct it before anything runs.
2. **Run the tool, never estimate.** Any number in the answer comes from a script in `${CLAUDE_PLUGIN_ROOT}/scripts/`, not from the model's arithmetic.
3. **Explain the result** for the person who asked, in their words.
4. **Say so when the ask is outside the product.** Name what is missing, and stop.

Agents decide, tools compute.
