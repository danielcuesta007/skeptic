# Contributing (pre-alpha)

Start with the [README](README.md) for installation and current limitations. Skeptic
is pre-alpha; real-project/provider acceptance is still in progress.

## Useful first contributions

- Report a reproducible bug using the issue template and a synthetic example.
- Fix an unclear installation instruction or a broken documentation link.
- Suggest an improvement by describing the problem and your current workaround.

Search existing issues before opening one. For a substantial code or architecture
change, discuss the approach in an issue first. Never upload a vault or a session
transcript to demonstrate a problem.

## Talking with users and contributors

Skeptic is judged by whether it solves a real problem, so explain changes in plain language
and back claims with evidence. Ask what someone needs before declining a request. Don't
promise more than the project can deliver, and raise problems early with the fix you recommend.

## Pull requests

**Open every pull request against `dev`, not `main`.** Fork, branch from `dev`, and
set `dev` as the base branch. `main` only receives release PRs that promote `dev`;
a PR opened against `main` will be retargeted to `dev` before review.

Keep each PR focused and describe Why / What / Testing / Review notes.

Preserve existing architecture and dirty work. Use synthetic fixtures, minimal changes,
and tests that catch behavior failures. Run `python3 tests/validate.py` before review.
Never include real notes, keys, indexes or user-specific configurations. Do not add
provider/network calls, note writes or automatic preference promotion without scope
approval. Keep instructions provider-neutral and state capability limits.

Before any merge, Claude, Codex or Cursor reviews the PR, findings are addressed or
explained, and the review is posted as "Review by Claude", "Review by Codex" or
"Review by Cursor", matching the reviewer. Risky or external actions need the
maintainer's approval.
