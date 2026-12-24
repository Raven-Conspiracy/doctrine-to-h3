# TypeScript v2 Functions

Foundry TypeScript v2 Functions live under `src/functions/`.

- Pure H3 and doctrine logic: `src/domain/`
- One default-exported function per file: `src/functions/<name>.ts`
- Matching Vitest tests: `src/functions/<name>.test.ts`

`h3-js` is pinned to the H3 v4 API (`h3-js@4.5.0`).

Public CI installs only public npm packages. Do not add `@foundry/*` or `@palantir/*` here unless the Foundry workspace provides them. `@osdk/functions` and `@osdk/unit-testing` are Foundry-only and are documented rather than installed. Unverified Foundry runtime details are marked `TODO(verify)`.
