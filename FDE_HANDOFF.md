# FDE Handoff Contract — Raven-Conspiracy/doctrine-to-h3

**Audience:** Palantir AI FDE (and any human engineer) importing this repository.

## What this repo is

A Foundry-native codebase that indexes **synthetic, unclassified** doctrine control measures onto H3 hex cells. It contains Python Functions and TypeScript v2 Functions only.

Task intake still follows the owner's `fde-todo` workflow. Open GitHub issues labeled `fde-todo` are units of work requested by the owner, Jacob Holmes (GitHub: `omnissiahcypher`, org: `Raven-Conspiracy`). Issues may be filed in this repository or referenced from `Raven-Conspiracy/fde-tasks`. Each issue follows the template in `.github/ISSUE_TEMPLATE/fde-todo.md`.

This repository **does** hold application code. When an issue's **Source repos** section names `https://github.com/Raven-Conspiracy/doctrine-to-h3`, implement the change here.

## Classification

Everything here is **UNCLASSIFIED, public-source or synthetic**. No CUI, no operational data, no real units or targets, no `.mil` or MSS credentials, and no private Foundry tokens. Treat any task as a request to build Foundry Functions, H3 indexing, specs, or tests over public or synthetic data.

## How to process tasks

1. Pull open issues with label `fde-todo`, highest priority first (`p1` > `p2` > `p3`), then oldest first.
2. Read the **Objective** and **Acceptance criteria** — those define done.
3. Confirm the task belongs in this repo. `none` in **Source repos** means greenfield work that may land here if the issue says so.
4. Start from `specs/` when the task needs a written contract. Keep I/O types explicit.
5. Keep pure H3 logic separate from Foundry wrappers. Add or update the matching pytest or Vitest test.
6. Record unresolved assumptions under **Open questions**; do not guess on anything that changes scope. Mark unverified Foundry runtime APIs with `TODO(verify)`.
7. Run `ruff check`, `pytest`, `tsc --noEmit`, and `vitest run` before reporting done.
8. When a task is done, report back against each acceptance criterion. On GitHub, comment on the issue and close it, or relabel it `fde-done`.

## Issue template (every task follows this)

| Section | Meaning |
|---|---|
| Objective | One sentence: what done looks like |
| Context | Why it's wanted, background |
| Source repos | Full GitHub URLs of affected repos, or `none` |
| Requirements | Concrete, testable requirements |
| Acceptance criteria | Checklist FDE verifies before closing |
| Constraints | Always includes unclassified/public-source/synthetic only |
| Open questions | Assumptions and unknowns |
| Original note | Cleaned transcript of the owner's voice note |

## Labels

- `fde-todo` — open task for FDE · `fde-in-progress` · `fde-done` · `fde-blocked`
- Type: `feature`, `bug`, `data`, `ontology`, `pipeline`, `research`, `docs`
- Priority: `p1` urgent · `p2` normal · `p3` someday

## Source repositories (all public)

| Repo | What it is |
|---|---|
| https://github.com/Raven-Conspiracy/doctrine-to-h3 | This repo: Foundry Python + TypeScript v2 doctrine-to-H3 Functions |
| https://github.com/Raven-Conspiracy/fde-tasks | Task inbox for `fde-todo` issues |
| https://github.com/Raven-Conspiracy/Inquisitor | Intelligence Orchestrator; large training corpus |
| https://github.com/Raven-Conspiracy/the-red-ledger | Russian Ground Forces Order of Battle intelligence application |
| https://github.com/Raven-Conspiracy/The-Fellowship | AI orchestration layer |
| https://github.com/Raven-Conspiracy/raveneye | Raveneye |
| https://github.com/Raven-Conspiracy/ravenswarm | PR swarming interface |
| https://github.com/Raven-Conspiracy/munitions-uav-wiki | Wiki of munitions, UAVs and EW systems, 2006–2026 |
| https://github.com/Raven-Conspiracy/intel-tradecraft-compendium | Intel tradecraft compendium (HUMINT, SIGINT, etc.) |
| https://github.com/Raven-Conspiracy/collection-management-wiki | US Joint Force collection management wiki |
| https://github.com/Raven-Conspiracy/red-team-commander-wiki | Doctrinal knowledge base for an OPFOR (Russian commander) roleplayer |

Work that changes H3 indexing, Foundry function wrappers, synthetic fixtures, or this repo's CI lands here. Other listed repos stay out of scope unless the issue names them.

## Implementation constraints for this codebase

- Python Functions live under `python-functions/python/python-functions/`.
- TypeScript v2 Functions live under `typescript-functions/src/functions/<name>.ts`.
- Pin `h3` and `h3-js` to the H3 v4 API.
- Public CI must remain token-free.
- Do not add Rust, Rattle, or Compute Modules.

## Pipeline

Voice note → owner's assistant (commercial cloud, unclassified only) → structured GitHub issue → FDE imports the named repo and works the `fde-todo` queue. No direct connection exists between the assistant and MSS; the public GitHub repos are the bridge.
