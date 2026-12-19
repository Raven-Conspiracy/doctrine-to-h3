# FDE spec template

Use this template for FDE-ready work in `Raven-Conspiracy/doctrine-to-h3`.

## Objective

One sentence describing what done looks like.

## Context

Why the change is wanted. Link the `fde-todo` issue if one exists.

## Classification constraint

- Classification: **UNCLASSIFIED**
- Data: public-source or **synthetic** only
- Forbidden: CUI, real operational units or targets, `.mil` or MSS credentials, private Foundry tokens

## Scope

- In scope:
- Out of scope:

## Inputs

| Name | Type | Description |
|---|---|---|
| exampleLatitude | Double | Synthetic WGS84 latitude |
| exampleLongitude | Double | Synthetic WGS84 longitude |
| exampleResolution | Integer | H3 resolution, 0–15 |

## Outputs

| Name | Type | Description |
|---|---|---|
| cell | string | H3 v4 cell index |

## Requirements

1. Keep pure H3 logic separate from Foundry wrappers.
2. Pin Python `h3` and TypeScript `h3-js` to the H3 v4 API.
3. Ship a small realistic synthetic example and a matching test.

## Acceptance criteria

- [ ] Behavior matches the typed inputs and outputs above
- [ ] Synthetic fixture or example covers the main path
- [ ] `ruff check`, `pytest`, `tsc --noEmit`, and `vitest run` pass
- [ ] No unclassified-data rule is violated
- [ ] Unverified Foundry runtime APIs are marked `TODO(verify)`

## Open questions

- None yet.
