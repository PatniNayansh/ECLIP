# ADR-0001: Tech Stack
Date: 2026-04-23
Status: Proposed

## Context

ECLIP is a new research pipeline built on top of an existing, working lidar processing
library (`doppy`). We need to choose the languages, frameworks, and storage formats that
ECLIP's own code will use. The choices must:

1. Be compatible with upstream `doppy` (Python 3.10+, Rust via PyO3/Maturin).
2. Be accessible to students in Columbia course SDEVU4650, who may not be expert engineers.
3. Support scientific reproducibility (CF-compliant data, traceable provenance).
4. Support two-site 24/7 operational use with nightly offload to AWS S3.
5. Align with CLAUDE.md §10.8 quality baseline.

---

## Decision

**ECLIP is a Python ≥ 3.10 project. It uses upstream `doppy` (in this fork's `src/doppy/`
and `crates/`) as its algorithm engine without modification.**

### Language and runtime
- **Python ≥ 3.10** — all ECLIP code under `src/eclip/`.
- Fully type-hinted; `mypy` or `pyright` in strict mode (see ADR-0003).
- No new Rust code in ECLIP. Rust crates (`crates/`) are inherited from the upstream fork
  and are treated as a black box — they are compiled and called only via `doppy`.

### Algorithm engine
- **`src/doppy/`** — upstream Python package (read-only for ECLIP).
- **`crates/`** — upstream Rust crates (read-only for ECLIP). Compiled by Maturin and
  exposed to Python as `doppy.rs`.
- ECLIP wraps `doppy` calls inside `src/eclip/processing/` (Phase 3). ECLIP never calls
  `doppy` internals directly — only the public API documented in `docs/api-doppy.md`.

### Storage
- **NetCDF4 + CF Conventions** — primary scientific data format, consistent with upstream
  `doppy` outputs and the broader atmospheric science community (Cloudnet, ACTRIS).
- **Local filesystem** — staging layer at each site. Daily NetCDF files written during
  processing. Schema defined in Phase 2 (`docs/data-schema.md`).
- **AWS S3** — primary long-term store. Nightly idempotent offload from each site.
  Bucket layout and key convention recorded in ADR-0004 (Phase 2 detail).

### Testing
- **pytest** — test runner for all ECLIP tests under `tests/eclip/`.
- Three-tier test layout: unit / integration / regression (see `tests/eclip/README.md`).

### Documentation
- Every module, function, and class must have a full docstring per CLAUDE.md §10.3.
- `docs/api-doppy.md` pins the interface contract between ECLIP and `doppy`.

---

## Alternatives considered

### Write our own lidar parser and SNR algorithm from scratch
Rejected. Upstream `doppy` already implements the Vakkari et al. (2019) algorithm in
well-tested, production-quality code with a Rust-backed parser. Re-implementing would
duplicate months of upstream work and risk introducing scientific errors. See CLAUDE.md §1.3.

### Use a different storage format (HDF5, Zarr, Parquet)
Rejected for now. NetCDF/CF is the community standard for atmospheric lidar data (used by
Cloudnet, ACTRIS, and the upstream `doppy` output format). Switching formats would break
interoperability with the broader scientific ecosystem. Zarr could be revisited in the
future if S3-native chunked access becomes a bottleneck (Future Work — CLAUDE.md §13.6).

### Use a monorepo structure with ECLIP only (discard upstream `doppy` structure)
Rejected — see ADR-0002.

---

## Consequences

**Easier:**
- ECLIP inherits a working, tested lidar algorithm on day one.
- Students interact only with clean Python APIs, not Rust internals.
- NetCDF outputs are immediately usable by collaborators already familiar with Cloudnet data.

**Harder:**
- Rust toolchain (Cargo + Maturin) must be installed to build from source, even for
  ECLIP-only development. Mitigation: provide pre-built wheels or a dev-container.
- Upstream `doppy` changes can break ECLIP. Mitigation: `docs/api-doppy.md` pins the
  interface; treat upstream API breaks as an ADR-level event.

---

## Open questions (defer to later ADRs)

| Question | Blocks | ADR |
|---|---|---|
| Dashboard framework (Dash / Streamlit / Panel) | Phase 5 | TBD |
| Scheduler (cron / Prefect / Airflow) | Phase 6 | TBD |
| Visualization library for publication figures (matplotlib / Plotly) | Phase 5 | TBD |
| Open-source license | Public release | ADR-0005 |
| AWS S3 bucket / region / credentials | Phase 2 | ADR-0004 |
