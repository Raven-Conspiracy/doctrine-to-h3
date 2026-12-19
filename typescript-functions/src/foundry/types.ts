/**
 * Local aliases for Foundry TypeScript v2 numeric types.
 *
 * Inside a Foundry TypeScript v2 repository, replace these aliases with:
 *   import type { Double, Integer } from "@osdk/functions";
 *
 * `@osdk/functions`, `@osdk/client`, `@osdk/unit-testing`, `@foundry/*`, and
 * `@palantir/*` live on Foundry's private registry and need a Foundry token.
 * Public CI stays on npm packages only.
 *
 * TODO(verify): Foundry's function registry accepts these local aliases, or
 * requires the `@osdk/functions` branded types at publish time.
 */
export type Integer = number;
export type Double = number;
