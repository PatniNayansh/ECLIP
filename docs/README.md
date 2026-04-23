# docs/

This directory holds all ECLIP documentation that lives outside the source code itself.
Read `CLAUDE.md` at the repo root first — it defines project context, ground rules, and
the build plan. This directory supplements that with domain vocabulary, reference materials,
design decisions, and operational guides.

## Contents

| File / Directory | Purpose |
|---|---|
| [`glossary.md`](glossary.md) | Plain-language definitions of every domain term used in ECLIP code and docs |
| [`references.md`](references.md) | Annotated list of papers, datasets, and external resources ECLIP depends on |
| [`api-doppy.md`](api-doppy.md) | Reference guide for the upstream `doppy` public API called by ECLIP |
| [`architecture.md`](architecture.md) | System design: pipeline overview, dataflow, module boundaries, schema summary |
| [`data-schema.md`](data-schema.md) | NetCDF schema and S3 key convention — filled in during Phase 2 |
| [`runbook.md`](runbook.md) | Operational runbook for on-call — filled in during Phase 6 |
| [`decisions/`](decisions/) | Architecture Decision Records (ADRs) and open-questions log (Q1–Q12) |
| [`formats-halo.md`](formats-halo.md) | Inherited from upstream doppy: Halo `.hpl` file format spec |
| [`formats-wls200s.md`](formats-wls200s.md) | Inherited from upstream doppy: WindCube WLS200S format spec |

## Conventions

- Every term used in ECLIP source code must have an entry in `glossary.md`.
- Every non-trivial design decision must have an ADR in `decisions/`.
- Open questions are tracked in `decisions/README.md` as Q1–Q12. Cite the Q-number
  (e.g., `<!-- Q3 -->`) inline wherever a document relies on an unresolved question.
- Do not add content that you'd have to invent — use `TODO` with a Q-reference instead.
