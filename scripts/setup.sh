#!/usr/bin/env bash
# Run once after "Use this template". A template copies files, not settings: this creates the labels
# and lists the settings you still set by hand. Needs the GitHub CLI (gh), signed in.
set -euo pipefail
repo=$(gh repo view --json nameWithOwner -q .nameWithOwner)
echo "Setting up $repo"

label() { gh label create "$1" --color "$2" --description "$3" --force >/dev/null && echo "  label: $1"; }
label hypothesis   5319e7 "PDLC: a belief to measure"
label from-business 0e8a16 "Came from the business"
label claude-review fbca04 "Run the AI reviewer on this PR"
label needs-triage d4c5f9 "Waiting for a human to triage"

cat <<EOF

Now set these by hand (Settings):
  1. Secrets and variables → Actions → New repository SECRET: ANTHROPIC_API_KEY  (a secret, never a variable)
  2. Actions → General → Workflow permissions: allow GitHub Actions to create and approve pull requests (only if you add AI-built PRs)
  3. Branches → protect main: require a PR and the CI check
Then open your first issue from the Hypothesis template.
EOF
