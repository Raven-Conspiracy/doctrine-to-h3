# doctrine-to-h3

**UNCLASSIFIED.** This repository uses public-source patterns and synthetic data only. It contains no CUI, no real operational units or targets, no `.mil` material, and no Foundry or MSS credentials.

`doctrine-to-h3` is a Foundry-native codebase that indexes synthetic doctrine control measures onto Uber H3 hex cells. It ships two Foundry function runtimes and nothing else:

- **Python Functions** in `python-functions/`
- **TypeScript v2 Functions** in `typescript-functions/`

There is no Rust, no Rattle, and no Compute Module code.

## Architecture

Pure H3 and doctrine logic stays in token-free modules. Foundry wrappers stay thin so public GitHub CI can run without private `@foundry/*` or `@palantir/*` packages.

```
synthetic-data/                  UNCLASSIFIED synthetic fixtures
python-functions/
  python/python-functions/
    doctrine_h3/                 pure Python H3 v4 core
    *_doctrine_*.py              thin @function wrappers
  tests/                         pytest
typescript-functions/
  src/domain/                    pure TypeScript H3 v4 core
  src/functions/<name>.ts        one TS v2 default export per file
  src/functions/<name>.test.ts   Vitest
specs/                           FDE-ready spec template
```

Both languages pin the **H3 v4** API:

- Python: `h3==4.5.1` (`latlng_to_cell`, `polygon_to_cells`, `LatLngPoly`)
- TypeScript: `h3-js@4.5.0` (`latLngToCell`, `polygonToCells`)

### Python Functions

Foundry discovers functions decorated with `@function` from `functions.api`. Inputs and outputs are typed. The wrappers import that decorator when the Foundry runtime is present and fall back to a local shim for public CI.

Inside Foundry, add `h3` through the Libraries side panel. Whether a given enrollment already provides `h3` is `TODO(verify)`.

### TypeScript v2 Functions

Each function lives in `typescript-functions/src/functions/<name>.ts`. The file name matches the function name, and the function is the default export. These files never use TypeScript v1 `@Function()` class decorators.

Foundry TypeScript v2 normally imports numeric aliases from `@osdk/functions` and unit-test helpers from `@osdk/unit-testing`. Those packages, along with other `@foundry/*` and `@palantir/*` runtime libraries, require a Foundry registry token. Public CI uses local `Integer` / `Double` aliases and Vitest instead. See `typescript-functions/src/foundry/types.ts`. Whether Foundry accepts those local aliases at publish time is `TODO(verify)`.

Do not rename or move a published TypeScript function file without an explicit decision. The file path is the function identity.

## Example functions

| Language | Function | What it does |
| --- | --- | --- |
| Python | `index_doctrine_point` | Index a WGS84 point to an H3 cell |
| Python | `cover_doctrine_area` | Cover a polygon with H3 cells |
| Python | `index_doctrine_control_measure` | Index a synthetic assembly area, checkpoint, or phase line |
| TypeScript v2 | `indexDoctrinePoint` | Same point index as the Python function |
| TypeScript v2 | `coverDoctrineArea` | Same polygon cover as the Python function |
| TypeScript v2 | `indexDoctrineControlMeasure` | Same control-measure index as the Python function |

The examples and tests use `synthetic-data/exercise-lantern-ridge.json`, a fictional tabletop overlay on international waters.

## Local development

Python 3.10+ and Node.js 22+ are enough for public CI.

```bash
# Python
cd python-functions
python3 -m pip install -e ".[dev]"
ruff check .
pytest

# TypeScript
cd typescript-functions
npm install
npx tsc --noEmit
npx vitest run
```

GitHub Actions runs the same four checks on push and pull request: `ruff check`, `pytest`, `tsc --noEmit`, and `vitest run`.

## Foundry import notes

This public repository is laid out so it can be copied into Foundry **Python functions** and **TypeScript v2 functions** repositories. SuperRepo packaging, Ontology SDK generation, and Live Preview publishing are Foundry-side steps and are marked `TODO(verify)` where this repo cannot confirm them.

Ontology edit functions are out of scope for the current scaffold. If they are added later:

- TypeScript v2 uses `createEditBatch` from `@osdk/functions`
- Python uses `FoundryClient().ontology.edits()` and reassigns array properties instead of mutating them in place

## FDE workflow

Read `FDE_HANDOFF.md` before picking up work. Specs live in `specs/`. Issues labeled `fde-todo` follow `.github/ISSUE_TEMPLATE/fde-todo.md`.

## License

MIT. See `LICENSE`.
