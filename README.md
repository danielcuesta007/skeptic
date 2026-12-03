<p align="center">
  <img src="assets/banner.png" alt="Skeptic: the meta-harness for your AI agents" width="100%">
</p>

# Skeptic

<p align="center">
  <a href="https://skeptic.pages.dev">Website</a> | <a href="https://skeptic.pages.dev/guide.html">Guide</a> | <a href="https://github.com/danielcuesta007/skeptic/discussions">Discussions</a> | <a href="https://github.com/danielcuesta007/skeptic/releases/latest">Latest release</a>
</p>
<p align="center">
  <a href="https://skeptic.pages.dev"><img src="https://img.shields.io/badge/Website-skeptic.pages.dev-0b0b0c?style=for-the-badge" alt="Website"></a>
  <a href="https://github.com/danielcuesta007/skeptic/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/danielcuesta007/skeptic/tests.yml?branch=dev&style=for-the-badge&label=tests" alt="Tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-f7f7f7?style=for-the-badge" alt="License: MIT"></a>
  <a href="https://github.com/danielcuesta007/skeptic/releases/latest"><img src="https://img.shields.io/github/v/release/danielcuesta007/skeptic?style=for-the-badge&color=3d3d3d" alt="Release"></a>
  <img src="https://img.shields.io/badge/macOS-Python%203.9%2B-8c8c8c?style=for-the-badge&logo=apple&logoColor=white" alt="macOS, Python 3.9+">
  <a href="https://danielcuesta007.com"><img src="https://img.shields.io/badge/Built%20by-DC%20Labs-0b0b0c?style=for-the-badge" alt="Built by DC Labs"></a>
</p>

**Your AI can change. Your knowledge stays.**

Skeptic is a **meta-harness**. Claude Code, Codex and Hermes are each a harness around a
model: tools, permissions and a working loop. Skeptic sits one level above them. It runs
no model of its own; it keeps your work and context outside any one engine. Hit your Claude
usage limit halfway through a task? Skeptic hands that same session to Codex, Hermes or a
local model, and it carries on from where you stopped. No copy-paste. No re-explaining.
No starting over.

<table>
<tr><td><b>One command when the limit hits</b></td><td>Press Ctrl+Z, type <code>skeptic</code>, pick the window and the engine. The new engine gets a handoff and keeps going in the same folder.</td></tr>
<tr><td><b>Every window, separately</b></td><td>Each open Claude session is listed by its tab title. Switch the one that stopped; the ones you're saving for later stay put.</td></tr>
<tr><td><b>Your memory, in plain files</b></td><td>Context comes from your last request, the files that changed and your project's own Markdown notes (STATUS.md, AGENTS.md). Nothing proprietary to export.</td></tr>
<tr><td><b>Asks before it reads</b></td><td>Only folders you approve, only the session you pick. Approvals survive restarts and can be revoked.</td></tr>
<tr><td><b>Any engine</b></td><td>Claude Code, Codex, Hermes Agent, Cursor Agent and Antigravity, plus local models through Codex. Switch back to Claude when your limit resets; the original session is untouched.</td></tr>
<tr><td><b>No account, no telemetry</b></td><td>Runs on your Mac. No sync service of its own; context goes only to the engine you choose to hand off to.</td></tr>
</table>

<p align="center">
  <img src="assets/demo.svg" alt="Skeptic hands a Claude session that hit its limit to Codex, which carries on" width="820">
</p>

> **Pre-alpha.** It works today and is tested on synthetic data; expect rough edges.
> Free forever under the MIT license: you only pay for the AI engines you already use.

---

## Quick install

```sh
brew tap danielcuesta007/skeptic https://github.com/danielcuesta007/skeptic
brew install skeptic && skeptic-setup
```

or, without Homebrew:

```sh
curl -fsSL https://skeptic.pages.dev/install.sh | sh
```

The one-line installer checks the release's SHA-256 before unpacking anything and only
writes inside your home folder ([read it first](apps/website/install.sh); it's short).
macOS, Python 3.9+, no admin rights.

## Get started with Claude Code

The fastest way to hack on Skeptic is to let an agent set it up. Open Claude Code (or
Codex, or Hermes) in an empty folder and paste:

```
Clone https://github.com/danielcuesta007/skeptic.git into this folder.
Read README.md, CONTRIBUTING.md and AGENTS.md if present, then install Skeptic
from source with python3 -B skeptic/apps/terminal/install.py and run the tests
with python3 tests/validate.py. Tell me what passed before changing anything.
```

## Community

Questions and ideas go in [Discussions](https://github.com/danielcuesta007/skeptic/discussions);
bugs go in [Issues](https://github.com/danielcuesta007/skeptic/issues). New here? Look for
[good first issues](https://github.com/danielcuesta007/skeptic/labels/good%20first%20issue).
Please read the [code of conduct](CODE_OF_CONDUCT.md) and [CONTRIBUTING](CONTRIBUTING.md).
Security reports go privately through the Security tab ([SECURITY.md](SECURITY.md)).

## What's in this repository

This repository contains the website, discovery prototypes, a read-only local project
app and the terminal switcher. It is not a knowledge editor or a replacement for Obsidian.

## Terminal switcher

A terminal-first switcher is now implemented; real existing-project/provider acceptance
is pending. No dashboard or prompt copy/paste required:

```sh
git clone https://github.com/danielcuesta007/skeptic && python3 -B skeptic/apps/terminal/install.py
export PATH="$HOME/.local/bin:$PATH"; rehash
```

Return from Claude Code to the shell in your existing project, then run `skeptic`
and choose Codex with Up/Down and Enter, or `skeptic continue --with codex`.
First use asks for explicit persistent read approval; `skeptic permissions revoke PATH`
revokes it. Claude is also a destination; detected loopback local models use Codex's
OSS adapter. Native commands prepare handoffs and require a return to shell for switching.
[Commands, installation, permissions, limitations and real acceptance](apps/terminal/README.md).
No commits, pushes or deployment are performed by the switcher.

## Layout

- `apps/website/` — the product site (skeptic.pages.dev) and `install.sh`.
- `Formula/skeptic.rb` — Homebrew formula; `scripts/release.sh` — release builder.
- `apps/local/` — local project approvals, attributed overviews and copyable resume prompts.
- `packages/discovery/` — local lexical index, three access modes and neutral receipts.
- `packages/discovery/baseline-v1/` — preserved V1 regression source and fixtures.
- `docs/` — architecture, product, roadmap, security and development plans.
- `tests/validate.py` — complete local validation entry point.

## Requirements and validation

Python 3.9+ and POSIX filesystem descriptor APIs for the local tools; no third-party
Python runtime packages or provider accounts are required for synthetic validation.
The website build requires Node 22+ with npm and its declared React, TypeScript
and Tailwind dependencies. Full validation installs the locked versions on a fresh checkout:

    python3 tests/validate.py

Step 43B: website eight-asset build/18 tests/11 mutations, local three-asset build/
60 tests/56 mutations, discovery 36/36, baseline 18/18 and one migration regression:
**133 tests and 121 mutations caught**. HTTP tests exercise actual parsing/handlers
with an in-memory transport; live socket/browser acceptance is pending. See the
[local MVP report](docs/ux/STEP43B-LOCAL-MVP.md) and the
[launch readiness report](docs/ux/STEP43A-LAUNCH-READINESS.md).
Website live at https://skeptic.pages.dev (Step 47; browser acceptance and live headers verified).
Is it safe to switch right now? Run `skeptic ready` (Step 46).

Approved identity: black and white with supporting neutral grays. “Not everything
is black and white.” Existing layouts and truthful implementation labels are retained.

## Preview

Local application (Python only, no installation/account):

```sh
python3 -B apps/local/app.py   # from the repository root
```

Open http://127.0.0.1:4317. Stop with Ctrl-C. Connect your vault and repository roots
with explicit read approval;
no note edits/uploads/provider calls. [First-use, security and removal guide](apps/local/README.md).
Real socket/browser acceptance is pending; [manual checklist](apps/local/BROWSER-ACCEPTANCE.md).

Website:

    cd apps/website
    npm ci
    npm run build
    npm run preview

Open http://127.0.0.1:4173. Stop with Ctrl-C. The demo reads no actual notes and
connects no accounts. The website preview applies the production Cloudflare
security headers, including its strict content security policy.

## Discovery sample

    cd packages/discovery
    PYTHONDONTWRITEBYTECODE=1 python3 run_demo.py

Uses only included synthetic notes. Writes its index to a new private temporary
cache outside this repository. Never point this pre-alpha at a private real vault.

## Status and boundaries

Step 41 review findings were fixed and regression-tested in Step 42; broader race,
resource and production security acceptance remain open. Browser acceptance, native
provider onboarding and safe install/uninstall remain release blockers. The website is
live at https://skeptic.pages.dev and installers ship with each GitHub release. See [roadmap](docs/roadmap/ROADMAP.md),
[migration](docs/development/MIGRATION.md), [GitHub plan](docs/development/GITHUB-PLAN.md)
and [license decision](LICENSE-DECISION.md).

The owner's private canonical project checkpoint remains outside this source
repository. Documentation here is product/development material, not another personal
memory system. Progress updates are manual; no hooks or sync services are installed.


## Managed multi-session work

Temporary-project managed switching now has current/selected/all scopes, explicit provider
contracts and a durable recovery journal. Engine runtime/native acceptance is incomplete;
active sources and production migration remain unsupported. The implementation is not
production ready. [Commands, evidence and limitations](apps/terminal/MANAGED.md).

## Continuity development notes

The isolated continuity slice adds checkpoint proposals, scoped verification receipts,
fixture-only reviewed writes, a portable skill, offline agent recovery contracts and
read-only engine observations. The existing desktop includes expandable continuity
cards and a compact view; it reports unconnected/unknown without an explicit fixture
engine. No new live hooks, login services or provider integrations are activated.

[Implementation, commands, security limits and live-readiness](docs/development/STEP44-CONTINUITY-IMPLEMENTATION.md).
[Portable continuity contract](skills/skeptic/references/continuity-contract.md).
Run the socket-independent validator as documented; full managed runtime acceptance
requires Unix sockets. Offline adapter tests do not establish real provider acceptance.

## Built with

Skeptic is designed and directed by Daniel J. Cuesta. AI coding agents did much of the hands-on work, and the git history records each one:

- **Claude Code** (Anthropic): most of the code, plus a written "Review by Claude" on most pull requests.
- **Cursor Agent**: co-authored commits on the Terminal handoff and its tests.
- **Codex** (OpenAI): an independent "Review by Codex" on 20+ pull requests.

Hermes Agent, Antigravity and local models are engines Skeptic hands work to; they join this list when they contribute to the repo itself.

---

Built by DC Labs, a Daniel J. Cuesta company.
