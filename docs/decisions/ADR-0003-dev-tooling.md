# ADR-0003: Dev Tooling — ruff / mypy / pre-commit for ECLIP
Date: 2026-04-23
Status: Proposed

## Context

ECLIP's coding standards (CLAUDE.md §10.8) require:

- **Formatter:** `ruff format` (or `black`)
- **Linter:** `ruff check` with a strict configuration
- **Type checker:** `mypy` or `pyright` in strict mode
- **Pre-commit hooks** enforcing the above on every commit

The upstream `doppy` fork already has its own tooling configuration:
- `prek.toml` — a pre-commit-style hook runner that enforces `ruff`, `mypy`,
  `cargo fmt`, `cargo clippy`, and a spell-checker (`typos`) on upstream code.
- `pyproject.toml` — contains `[tool.ruff]` and `[tool.mypy]` sections for `doppy`.

The challenge: ECLIP needs to enforce these tools on `src/eclip/` and `tests/eclip/`
without accidentally running them on upstream files (which pass under upstream's own
config) and without breaking the upstream `prek.toml` CI.

---

## Decision

**Tooling wiring is deferred to a follow-up plan after Phase 0. No changes to
`pyproject.toml`, `prek.toml`, or any upstream config file will be made in Phase 0.**

This ADR records the *intent* and the *open question* that must be resolved before
tooling is wired.

**Intended final state:**
- `ruff format` and `ruff check` run on `src/eclip/` and `tests/eclip/` on every commit.
- `mypy` (or `pyright`) in strict mode runs on `src/eclip/` on every commit.
- Pre-commit hooks enforce the above automatically.
- Upstream `src/doppy/` and `crates/` continue to be checked by the upstream config
  unchanged.

**Tools chosen (per CLAUDE.md §10.8):**
- `ruff` — formatter and linter (replaces `black` + `flake8` + `isort` in one tool).
- `mypy` — type checker (upstream already uses this; reuse the same tool for consistency).
- `pre-commit` — hook runner for ECLIP-specific checks.
- `pytest` — test runner (Phase 0 scaffold, wired in Phase 1 when first tests are added).

---

## Alternatives considered

### Extend upstream `prek.toml` to cover `src/eclip/`
Possible, but risky in Phase 0. `prek.toml` is an upstream file — editing it risks
merge conflicts when absorbing upstream updates. Also, `prek.toml` uses the `prek` runner
(not standard `pre-commit`), which is not widely documented. Prefer a separate ECLIP hook
config if possible.

### Add a separate `.pre-commit-config.yaml` for ECLIP only, scoped to `src/eclip/`
Preferred option. Standard `pre-commit` with path filters (`files: ^src/eclip/`) would
cover ECLIP code without touching upstream paths. Does not require editing upstream files.
**This is the approach to validate in the follow-up tooling plan.**

### Use `pyright` instead of `mypy`
`pyright` is faster and has better inference in some cases. However, upstream `doppy` uses
`mypy` (configured in `pyproject.toml`). Using the same type checker reduces tooling
surface area. Either is acceptable — confirm with the PI before the follow-up plan.

---

## Consequences

**While tooling is unwired (Phase 0):**
- No automated enforcement of formatting or type-checking for ECLIP code.
- Contributors must run `ruff format src/eclip/` and `mypy src/eclip/` manually.
- The Phase 0 scaffolding files have no logic to type-check, so this is low risk.

**When tooling is wired (follow-up plan):**
- Every ECLIP commit is clean: formatted, linted, type-checked.
- New contributors get immediate feedback on standard violations.
- Scientific code quality is enforced structurally, not by convention.

---

## Open question blocking wiring

**Which approach for hook config?**
- Option A: Separate `.pre-commit-config.yaml` scoped to `src/eclip/` and `tests/eclip/`
  (does not touch upstream files; preferred but needs validation).
- Option B: Extend `prek.toml` with ECLIP-specific targets (simpler if `prek` supports
  path scoping; risks upstream merge conflicts).

Resolve this before writing the follow-up tooling plan. The PI should also confirm:
- `mypy` vs. `pyright` preference
- Whether strict mypy flags (`--strict` or per-module `[[overrides]]`) should be phased in
- Whether `pytest` should be added to the pre-commit hook or only to CI
