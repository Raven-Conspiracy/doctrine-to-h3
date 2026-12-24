# Python Functions

Foundry Python Functions live under `python/python-functions/`.

- Pure H3 and doctrine logic: `python/python-functions/doctrine_h3/`
- Thin `@function` wrappers: `python/python-functions/*.py`
- Local tests: `tests/`

`h3` is pinned to the H3 v4 API (`h3==4.5.1`). Inside Foundry, add `h3` through the Libraries side panel. Package availability in a given Foundry enrollment is `TODO(verify)`.

Public CI installs only PyPI packages. The private `functions.api` module is imported when present and replaced with a local shim otherwise.
