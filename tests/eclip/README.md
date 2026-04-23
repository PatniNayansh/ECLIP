# tests/eclip/ — ECLIP Test Suite

This directory holds all tests for the ECLIP pipeline. It is separate from the upstream
`doppy` test suite (in `tests/` top-level), which is read-only for ECLIP work.

See CLAUDE.md §10.6 for the testing ground rules: tests are part of the deliverable,
not an afterthought. Every function with non-trivial logic needs a unit test.

---

## Three-tier layout

| Directory | Purpose | When to add |
|---|---|---|
| `unit/` | Test a single function or class in isolation — no file I/O, no network, no doppy calls unless mocked | Every non-trivial function in `src/eclip/` |
| `integration/` | Test a full pipeline stage end-to-end using small bundled sample files from `fixtures/` | Each phase as it is completed |
| `regression/` | Assert that known inputs produce outputs within expected numerical bounds — guards against silent scientific regressions | Phase 3 onwards, once real data is available |

## Fixtures

Small bundled sample files live in `fixtures/`. Large data files are `.gitignored`
under `data/` at the repo root — see `data/README.md`.

Request sample `.hpl` + `Background_*.txt` files from the lab (open question Q11)
before writing Phase 1 integration tests.

## Running the tests

```sh
# TODO: fill in once pytest is wired (ADR-0003 follow-up)
pytest tests/eclip/
pytest tests/eclip/unit/
pytest tests/eclip/integration/
pytest tests/eclip/regression/
```
