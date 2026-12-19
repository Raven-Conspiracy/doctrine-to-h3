# RULES.md

Engineering, security, typing, and CI rules for `Raven-Conspiracy/doctrine-to-h3`.

## Security and classification

- Treat every file as **UNCLASSIFIED**.
- Use public-source patterns and synthetic data only.
- Do not add CUI, classified text, real operational units, real targets, `.mil` URLs or credentials, MSS credentials, or private Foundry tokens.
- Keep fixtures in `synthetic-data/` clearly labeled `UNCLASSIFIED` and `synthetic`.
- If a requested change would require non-public operational data, stop and record the blocker. Do not invent substitute operational details.

## Engineering

- Foundry-native only: Python Functions and TypeScript v2 Functions.
- No Rust, no Rattle, no Compute Modules.
- Separate pure domain/H3 logic from thin Foundry wrappers.
- Prefer small, readable functions over framework scaffolding.
- Every feature ships with a small realistic example and a matching test.
- Do not rename or move published TypeScript v2 function files without an explicit decision.

## Typing

- Python: type every function input and output. Prefer `functions.api` aliases (`Integer`, `Double`) in Foundry wrappers.
- TypeScript: enable `strict`. Annotate every exported function. Use exhaustive `switch` handling for unions, with a `never` default.
- Keep imports at the top of each module.
- Pin H3 libraries to the v4 API. Do not call H3 v3 names such as `geo_to_h3` or `geoToH3`.

## Foundry runtime

- Python published functions use `@function`.
- TypeScript published functions are one default export per file, and the file name matches the function name.
- Mark any Foundry runtime API that has not been verified in this repository with `TODO(verify)`.
- Public CI must not depend on private `@foundry/*` or `@palantir/*` packages.

## CI

GitHub Actions must stay green on push and pull request:

- `ruff check`
- `pytest`
- `tsc --noEmit`
- `vitest run`

Do not merge a change that skips these checks or that adds a private registry token requirement to them.
