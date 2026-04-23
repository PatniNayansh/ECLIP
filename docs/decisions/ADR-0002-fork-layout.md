# ADR-0002: Fork Layout — ECLIP alongside upstream doppy
Date: 2026-04-23
Status: Proposed

## Context

This repository is a **manual fork** of `actris-cloudnet/doppy` (not a GitHub fork). The
upstream code includes:

- `src/doppy/` — Python package implementing the Vakkari et al. (2019) SNR algorithm
- `crates/` — Rust crates for raw file parsing, benchmarking, and testing
- `pyproject.toml`, `Cargo.toml`, `prek.toml` — build and tooling configuration
- `tests/`, `tools/`, `docs/formats-*.md` — upstream tests and format documentation

ECLIP needs to add a substantial new pipeline (ingestion, storage, processing, products,
validation, visualization, ops) on top of this foundation without:

1. Breaking the upstream code (which must remain runnable as `doppy`).
2. Making future upstream syncs (absorbing bug fixes or new instrument support) impossible.
3. Confusing contributors about which code is ECLIP's vs. upstream's.

---

## Decision

**ECLIP code lives exclusively under `src/eclip/`. Upstream `doppy` code under `src/doppy/`
and `crates/` is read-only for ECLIP work.**

The repository layout is:

```
src/
├── doppy/     ← upstream engine, read-only
└── eclip/     ← ECLIP pipeline, all new ECLIP code goes here
```

`src/eclip/` is a standard Python package that imports `doppy` as a sibling package
(`import doppy`). ECLIP does not subclass, monkey-patch, or otherwise modify `doppy`
internals. The interface between them is the public API documented in `docs/api-doppy.md`.

**Upstream files that must never be modified by ECLIP work:**
`src/doppy/**`, `crates/**`, `pyproject.toml`, `Cargo.toml`, `Cargo.lock`, `prek.toml`,
`_typos.toml`, `tests/` (top-level), `.github/`.

If an upstream bug or limitation requires a workaround, the workaround lives in
`src/eclip/` and is documented with a comment citing the upstream issue. It is never
patched inline in `src/doppy/`.

---

## Alternatives considered

### Rename `src/doppy/` to `src/eclip/` and restructure the entire repo
Rejected. This would make future upstream syncs a manual diff nightmare — every upstream
fix would have to be cherry-picked into a renamed package. The separation of `src/doppy/`
(upstream engine) and `src/eclip/` (ECLIP pipeline) is the cleanest boundary for
long-term maintainability.

### Use a Git submodule or subtree for upstream `doppy`
Considered. A submodule would make the upstream boundary explicit and automatable. However:
(a) the repo was already created as a manual fork, not a submodule;
(b) the Rust crates in `crates/` must be compiled as part of the same Maturin build;
(c) restructuring now would require changes to `pyproject.toml` and CI, risking breakage
before ECLIP is even started.
Deferred: could be revisited in future infrastructure work (CLAUDE.md §13.6).

### Keep ECLIP code in the repo root (not under `src/`)
Rejected. Python packaging convention (PEP 517/518 with `src/` layout) and the existing
`pyproject.toml` already use `src/`. Adding ECLIP flat at the root would create import
ambiguities and complicate packaging.

---

## Consequences

**Easier:**
- Upstream `doppy` updates can be absorbed by copying the relevant files into `src/doppy/`
  and `crates/` — no structural changes needed.
- Clear attribution: any file under `src/eclip/` is ECLIP's responsibility; anything under
  `src/doppy/` or `crates/` is upstream's.
- ECLIP can be packaged and distributed independently once it matures.

**Harder:**
- Contributors must consciously distinguish "is this an upstream doppy bug or an ECLIP bug?"
  Mitigation: `docs/api-doppy.md` documents exactly which `doppy` behaviors ECLIP relies on.
- Running `import eclip` requires the `doppy` Rust extension to be compiled first
  (`maturin develop`), because `eclip.processing` calls `doppy` which loads `doppy.rs`.
  Mitigation: document in the Quick Start (README.md) and consider a pre-built wheel.
- `pyproject.toml` currently only declares `doppy` as the package. ECLIP's package entry
  must be added in Phase 0 tooling wiring (see ADR-0003) without breaking the upstream
  `doppy` build.
