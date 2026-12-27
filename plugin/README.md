# plugin/ - the product

This folder is the product. It is the only thing shipped to users: skills, agents, and the scripts they call, with their data.

Everything else in the repo (evals, dev tools, platform skills for working on the repo) stays out of the plugin.

Test it locally with `claude --plugin-dir ./plugin`.

The skill in `skills/example-skill/` is a placeholder. Replace it with the first real skill, and note its Input and Output at the top.
