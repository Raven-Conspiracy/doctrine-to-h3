# AGENTS.md

Instructions for coding agents and human engineers working in `Raven-Conspiracy/doctrine-to-h3`.

This repository is **UNCLASSIFIED**. Use public-source patterns and synthetic fixtures only.

## Foundry rules

1. **TypeScript v2 only.** One default-exported function per file. The file name equals the function name. Never use TypeScript v1 `@Function()` class decorators from `@foundry/functions-api`.
2. **Python Functions.** Always decorate published functions with `@function` from `functions.api` (the local shim re-exports that decorator when Foundry is absent). Type every input and output.
3. **Never rename or move a published TypeScript function file** without an explicit decision. The file path is the published function identity.
4. **Every new function ships with a test.** Follow the `palantir/osdk-ts` unit-testing pattern: every feature includes a small realistic example and a matching test.
5. **Ontology edits.** TypeScript v2 uses `createEditBatch`. Python uses `FoundryClient().ontology.edits()` and reassigns array properties instead of mutating them in place.
6. **Unclassified data only.** Use synthetic fixtures. Put no secrets, tokens, CUI, `.mil` material, or real operational units or targets in the repo.
7. **Mark unverified Foundry APIs** with `TODO(verify)` instead of guessing.

## osdk-ts example rule

Every feature ships with a small realistic example and a matching test. Keep the example readable. Put edge-case coverage in additional tests, not in the example itself.

Current examples:

- Python: `index_doctrine_point`, `cover_doctrine_area`, `index_doctrine_control_measure`
- TypeScript v2: `indexDoctrinePoint`, `coverDoctrineArea`, `indexDoctrineControlMeasure`
- Fixture: `synthetic-data/exercise-lantern-ridge.json`

## Layout rules

- Keep H3 math and fixture parsing in pure modules with no Foundry imports.
- Keep Foundry wrappers thin.
- Pin Python `h3` and TypeScript `h3-js` to the H3 v4 API.
- Public CI must stay installable without private Foundry registry tokens.
- Do not add Rust, Rattle, or Compute Module projects.

## Local checks

```bash
cd python-functions && ruff check . && pytest
cd typescript-functions && npx tsc --noEmit && npx vitest run
```

Read `RULES.md` and `FDE_HANDOFF.md` before changing behavior or closing an `fde-todo` issue.
