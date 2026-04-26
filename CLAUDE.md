# ECLIP — CLAUDE.md — Project Guide for Claude Code

> **ECLIP** is the project name. The full expansion of the acronym is **TBD — see open question Q1 in the clarifying-questions log (top of `docs/decisions/README.md`).**
>
> **Read this file in full before starting any work on ECLIP.**
> This document defines ECLIP's context, ground rules, and expected workflow.
> It is also the single source of truth for onboarding any new collaborator, human or AI.

---

## 1. ECLIP Overview

### 1.1 Research Background

ECLIP is conducted at the **Environmental Fluid Dynamics and Atmospheric Physics Lab (EFPL) at Columbia University** (https://efpl.engineering.columbia.edu/). The research goal is to **identify and map urban pollution hotspots across the New York metropolitan area using Doppler lidar remote sensing**, with an equity-aware framing that supports community organizations and public-health stakeholders.

ECLIP is a **co-designed** effort with Stony Brook University (SBU), SIUC, and the New York City Department of Health (NYCDOH). It is tied to an educational component through Columbia course **SDEVU4650**.

### 1.2 What a Doppler Lidar Is (Plain Language)

A Doppler lidar is a laser-based analog of radar. It fires short laser pulses into the atmosphere; tiny particles in the air (dust, aerosols, pollution, water droplets) scatter a small fraction of that light back to a detector. By measuring:

- **How much light comes back** → how much particulate matter is present at each altitude.
- **How long the light takes to return** → the altitude (time × speed of light).
- **The color/frequency shift of the returning light** → how fast the air is moving at that altitude (Doppler effect).

Each laser shot produces a vertical profile of the atmosphere, divided into ~400 "range gates" (~30 m thick slices), from ground level up to ~12 km. Stacking profiles over time yields a 2D picture of the atmosphere above the instrument.

### 1.3 The Scientific Problem ECLIP Solves

The limiting factor for Doppler lidar sensitivity is **instrumental noise**, not physics. The raw signal-to-noise ratio (SNR) reported by the instrument's built-in software contains small but systematic errors because:

1. The noise floor is not flat — it varies with range gate and internal temperature.
2. Hourly background checks used to estimate noise are themselves noisy (point-by-point).
3. The amplifier occasionally misbehaves, introducing offsets in the signal.

These errors limit detection of **weak aerosol layers**, **high-altitude cirrus clouds**, and **subtle turbulent features** — exactly the signals needed to map pollution dispersion.

A published post-processing algorithm (Vakkari et al., 2019, *Atmospheric Measurement Techniques*) improves sensitivity by a factor of 5 or more, pushing the detection limit down to −32 dB. ECLIP implements, extends, and operationalizes this algorithm for NYC pollution monitoring.

### 1.4 What ECLIP Builds

A full data pipeline that:

1. **Ingests** raw Halo Doppler lidar data (measurement profiles + hourly background check files) from **two 24/7 measurement sites**, supporting VAD, Stare, and Wind Profile scan modes.
2. **Processes** raw data through the improved SNR correction algorithm (Vakkari et al. 2019).
3. **Stores** processed data in NetCDF locally as a staging layer, then **syncs nightly to AWS S3** as the primary long-term store.
4. **Derives** higher-level products: aerosol backscatter, mixing layer height, vertical wind statistics, horizontal winds from VAD.
5. **Validates** retrievals against external datasets (NYCCAS, community sensor networks) via a Cross-Source Validation module.
6. **Visualizes** results — including a candidate source list with per-detection confidence tiers and a parity dashboard comparing ECLIP to reference sensors.
7. **Serves** processed data, partner briefs, and student-facing analysis notebooks to researchers, partners, community organizations, and students.
8. **Monitors** itself — uptime, QC pass rates, ops-health pings — from day one.

---

## 2. Research Logic Framework

ECLIP is governed by a formal **Inputs → Activities → Outputs → Outcomes → Impact** logic model. This defines what counts as success at every level of the project. All technical, operational, and communication decisions should trace back to this framework.

### 2.1 Inputs

- LiDAR instrument: **Lumibird (Halo Photonics) StreamLine-CR, System 289**.
- Software, PI and Co-Is, student effort, partner access.
- Validation datasets: **NYCCAS** (New York City Community Air Survey) and **community sensor networks**.
- Seed funds.
- Site infrastructure: power, ethernet, enclosures; partner permissions; operational SOPs; **AWS S3 storage**; code repository.
- Course **SDEVU4650** staff/time; rubrics and short surveys; partner review sessions.

### 2.2 Activities

- Co-design with SBU, SIUC, and NYCDOH.
- Continuous 24/7 scanning at **two sites**.
- Auto-QC (quality control) and data offload.
- Signal processing pipeline.
- Cross-source corroboration (lidar vs NYCCAS vs community sensors).
- Partner reviews; concise briefs; student field/analysis modules.
- Operational health pings; nightly offload to S3; weekly roll-ups; mid-term and end-of-semester syntheses.
- Pre/post student assessments; student participation in deployment, data handling, analysis, and communications.

### 2.3 Outputs

- Valid scan logs.
- Processed detections.
- **Candidate source lists with confidence tiers** (high / medium / low). Each detected pollution hotspot carries a documented confidence score. This is a first-class deliverable.
- **Reproducible notebook plus cleaned dataset** — the primary research artifact, runnable end-to-end by someone outside the project.
- Partner briefs and student artifacts.
- QC summaries (% pass rates), deployment/uptime metrics, **parity dashboard**, event sign-ins, project log.
- Student maps, figures, and brief slides.

### 2.4 Outcomes

- Demonstrated feasibility and limits of lidar-based detection in dense urban settings.
- Transferable workflow across two neighborhoods.
- Partner organizations and agency staff use ECLIP evidence in meetings, memos, or pilots; requests for method reuse or scale-up.
- Documented student skill gains and confidence to work in community-engaged, data-intensive projects.

### 2.5 Impact

More complete, **equity-aware emissions inventories** → better air-quality modeling and **fairer policy responses** in NYC, with transfer potential to other cities.

---

## 3. Instrument Specifics

ECLIP targets a **Halo Photonics StreamLine Doppler wind lidar, System 289**, branded by Lumibird as **StreamLine-CR**.

**Why the specific variant matters.** Vakkari et al. (2019) documents that noise-floor behavior differs across the StreamLine, StreamLine Pro, and StreamLine XR variants. The amplifier characterization and SNR correction coefficients depend on which variant System 289 actually is. We must confirm the variant early in Phase 1 and record the decision as an ADR (see `docs/decisions/ADR-0006-streamline-variant.md` — placeholder).

**What we know today:**
- System ID: 289
- Vendor: Lumibird (Halo Photonics)
- Branded model: StreamLine-CR
- Variant mapping (Streamline / Pro / XR) to Vakkari's classification: **TBD — open question Q5.**

---

## 4. Scan Modes and What They Produce

ECLIP's dataset contains three scan types. Every stage of the pipeline — ingestion, storage schema, processing, derived products — must handle all three.

### 4.1 VAD (Velocity Azimuth Display)

A 360° azimuth sweep at a fixed elevation angle. The laser traces a cone in the sky. By fitting the Doppler velocities measured around that cone, the full **horizontal wind vector** (speed and direction) can be reconstructed at each height. This is the primary input for wind profile retrieval.

### 4.2 Stare

The laser points straight up (elevation = 90°). Over time, this produces vertical profiles of **backscatter intensity** and **vertical Doppler velocity**. This is the primary input for:

- Mixing layer height (MLH).
- Turbulence statistics (σ²_w, the variance of vertical velocity).
- Aerosol backscatter (β).

### 4.3 Wind Profile

A **derived product**, not a raw scan mode. This is VAD data processed into a single, clean vertical profile of wind speed and direction vs. height. Produced in Phase 4 from the VAD input. Documented here so nobody confuses it for a raw measurement.

---

## 5. Deployment Architecture

- **Two measurement sites**, running continuously 24/7. Locations: **TBD — open question Q2.**
- **Local NetCDF** is a staging layer; **AWS S3** is the primary long-term store.
- **Nightly offload** from each site to S3, triggered from the field systems.
- **Weekly roll-ups** and mid-term / end-of-semester syntheses are part of the pipeline cadence.
- **Operational health pings** from each site are a day-one deliverable, not Phase 6 polish.

The storage phase (Phase 2) and operationalization phase (Phase 6) of the build plan reflect this split between local staging and S3 primary storage.

---

## 6. Validation Data Sources

Cross-source corroboration is a **mandatory** activity, not optional. ECLIP processed outputs must be alignable in time and space with:

- **NYCCAS** (New York City Community Air Survey) — NYCDOH's neighborhood air quality monitoring program.
- **Community sensor networks** — likely PurpleAir or similar; exact network to be confirmed (open question Q3).

A dedicated **Cross-Source Validation** module (Phase 4.5 in the build plan) aligns ECLIP retrievals against these references and produces agreement metrics that feed the parity dashboard.

---

## 7. Partners and Stakeholders

ECLIP is co-designed with:

- **SBU** — Stony Brook University (atmospheric science partner).
- **SIUC** — acronym not yet confirmed (open question Q4). Candidates: Southern Illinois University Carbondale, a local community-based organization, or another partner institution.
- **NYCDOH** — New York City Department of Health (policy and health-impact partner; also the source of NYCCAS data).

**Partner briefs** — short, non-technical summaries of findings for non-scientist stakeholders — are a first-class deliverable, not documentation afterthoughts. They are produced at each synthesis point (mid-term, end-of-semester, and on partner request). Briefs live under `reports/partner-briefs/` in the repo.

---

## 8. Educational Component

ECLIP is tied to Columbia course **SDEVU4650**. This has concrete implications for how the code is written and organized:

- Code must be **approachable** for students who are not yet experts in atmospheric science or software engineering. Favor clarity over cleverness.
- **Jupyter notebooks** are a first-class deliverable alongside the production pipeline. Students use these for analysis modules.
- **Pre/post assessments** and rubrics track learning outcomes. The project produces maps, figures, and slide artifacts that feed into student work.
- The `notebooks/` directory is split:
  - `notebooks/research/` — exploratory analysis by researchers (not for production).
  - `notebooks/student/` — course assignments and teaching material, cleanly versioned.
- Pipeline APIs exposed to notebooks must be stable and documented; breaking them mid-semester is a real cost.

---

## 9. Equity and Policy Considerations

The Impact row of the logic framework names **"equity-aware emissions inventories"** and **"fairer policy responses"**. This shapes technical decisions; it is not decoration.

- **Neighborhood granularity.** Hotspot detection must be reported at a granularity fine enough to surface environmental-justice concerns. Exact granularity (block / census tract / community district): **TBD — open question Q10.**
- **Audience.** The dashboard and briefs must be usable by community organizations and non-technical readers, not only scientists.
- **Openness.** Data sharing and open-source licensing are expected. The license choice is recorded in `docs/decisions/ADR-0005-license.md` (placeholder) — open question Q7.
- **Provenance.** Every published figure or statistic must be traceable to the exact code revision and input data that produced it.

---

## 10. Ground Rules for Working on ECLIP

These rules apply to **every** interaction and **every** code change. They are not optional.

### 10.1 No One-Shotting — Ever

**Do not attempt to build large pieces of ECLIP in a single pass.** Doppler lidar data processing is scientifically subtle; errors compound silently; and incorrect code can look "working" while producing meaningless output.

The expected workflow for any non-trivial task:

1. **Ask clarifying questions first.** Even if the request seems clear, surface assumptions and confirm them before writing code.
2. **Propose a plan** and wait for approval before implementation.
3. **Implement in small, reviewable increments.** One function, one module, one feature at a time.
4. **Pause for review after each increment.** Do not continue to the next step without explicit confirmation.
5. **Verify with real or synthetic data** whenever possible before moving on.

If the user says "just do it" or "do the whole thing," **still break it into steps and pause between them** — but move faster through each step. Never skip the planning phase entirely.

### 10.2 Always Ask Clarifying Questions

Before writing any code, ask about:

- **Inputs:** What file format? What file names? What's the expected structure? Is sample data available?
- **Outputs:** What format does the user want? What fields are required?
- **Scope:** Is this a prototype, a one-off analysis, or production code?
- **Constraints:** Python version? Dependencies allowed? Deployment target?
- **Uncertainty:** If any part of the request is ambiguous, ask — do not guess.

Err on the side of asking **one too many** questions rather than one too few. A thirty-second clarification saves hours of rework.

### 10.3 Documentation Is Not Optional

**Every single piece of code must be documented well enough that a new team member — or another AI with zero prior context — can understand what it does and why.**

This means:

- **Every module** starts with a docstring explaining its purpose, its place in the pipeline, and the scientific context (e.g., "This module implements the amplifier response characterization described in Section 3.2 of Vakkari et al. 2019.").
- **Every function and class** has a full docstring: purpose, parameters (with physical units), returns, raises, and a short example if non-trivial.
- **Every non-obvious line or block** has an inline comment explaining *why* (not just *what*).
- **Every scientific formula** includes a reference to the paper or textbook it comes from, the equation number, and a plain-language restatement.
- **Every magic number** (threshold, range, coefficient) is a named constant with a comment explaining where it came from.
- **Every data structure** has its schema documented — shape, dtype, units, coordinate system.

If writing the documentation feels like too much work, the code is probably too complex and should be broken down further.

### 10.4 A README in Every Directory

Each directory must contain a `README.md` explaining:

- What this directory is for.
- What each file inside does (one-line summary per file).
- How the contents fit into the overall pipeline.
- Any directory-specific conventions.

### 10.5 Write Decision Logs, Not Just Code

When making a non-trivial design decision (picking a library, choosing a data format, setting an algorithm parameter), record it in `docs/decisions/` as a short Architecture Decision Record (ADR). Format:

```
# ADR-NNN: [Short title]
Date: YYYY-MM-DD
Status: Proposed | Accepted | Superseded by ADR-XXX

## Context
What problem are we solving? What constraints apply?

## Decision
What did we decide and why?

## Alternatives considered
What else did we think about, and why did we not pick it?

## Consequences
What are the trade-offs? What does this decision make harder or easier later?
```

Anyone joining ECLIP should be able to read the ADRs and understand why the codebase looks the way it does.

### 10.6 Test as You Go

- **Unit tests** for every function with non-trivial logic (anything beyond thin glue code).
- **Integration tests** for each pipeline stage, using a small bundled sample dataset.
- **Regression tests** for scientific outputs — e.g., "given this known input day, SNR₂ mean in cloud-free region must fall within these bounds."

Tests are part of the deliverable, not an afterthought.

### 10.7 Never Silently Change Scientific Behavior

If a change could affect the numerical output of the pipeline (even slightly), flag it explicitly in the commit message and the changelog. **Scientific reproducibility depends on it.**

### 10.8 Code Quality Baseline

- **Python ≥ 3.10**, fully type-hinted.
- **Formatter:** `ruff format` (or `black`).
- **Linter:** `ruff check` with a strict config.
- **Type checker:** `mypy` or `pyright` in strict mode.
- **Pre-commit hooks** enforce the above on every commit.

No merges to `main` without these passing.

---

## 11. What Needs to Be Built — Build Plan

ECLIP is structured in phases. **Do not start a later phase before the earlier one is complete, tested, and documented.** Each phase ends with a working, reviewable deliverable.

**Timeline caveat:** the original 13-week plan did not account for two sites, S3 storage, cross-source validation, partner briefs, and the educational component. A revised timeline proposal lives at the end of this section.

### Phase 0 — Foundation

Goal: a clean, documented repository skeleton with no pipeline code yet.

- [ ] Author `CLAUDE.md` at repo root (this file).
- [ ] Refresh top-level `README.md` with ECLIP overview and pointer to `CLAUDE.md`.
- [ ] Set up dev tooling: `ruff`, `mypy`, `pytest`, `pre-commit` (deferred via ADR — do not edit upstream `pyproject.toml` in Phase 0).
- [ ] Create the directory structure (see Section 12).
- [ ] Write `docs/glossary.md` defining every domain term (SNR, range gate, background check, MLH, VAD, β, σ_vr, σ²_w, depolarization, etc.).
- [ ] Write `docs/references.md` listing every paper, dataset, and external resource ECLIP depends on.
- [ ] Create ADR-0001 (tech stack), ADR-0002 (fork layout), ADR-0003 (dev tooling) per the original Phase 0 plan.
- [ ] Create ADR placeholders ADR-0004 through ADR-0008 (introduced by this scope update — see `docs/decisions/`).

### Phase 1 — Data Ingestion

Goal: reliably read raw Halo Doppler lidar data into well-typed Python objects, covering **VAD, Stare, and Wind Profile** inputs from **both sites**.

- [ ] Parser for Halo `.hpl` measurement files (all three scan modes).
- [ ] Parser for `Background_ddmmyy-HHMMSS.txt` background check files.
- [ ] Data model (Pydantic or dataclasses) for measurement profiles, background checks, and scan-mode metadata.
- [ ] **Site-aware ingestion** — every record tagged with site ID.
- [ ] File-watcher service that detects new files in a configured directory and triggers ingestion, per site.
- [ ] Unit tests with bundled sample files per scan mode (request a sample from the lab).
- [ ] ADR: confirm StreamLine variant for System 289 (ADR-0006) — required before Phase 3.
- [ ] ADR: use existing `actris-cloudnet/doppy` (upstream in this fork) as the parser/engine, or write our own? Original plan recommends `doppy`.

### Phase 2 — Storage Layer (Local NetCDF + S3 Sync)

Goal: ingested data is written to NetCDF locally and synced to S3.

- [ ] Define the NetCDF schema (dimensions, variables, units, metadata attributes) following CF conventions. Must encode site ID, scan mode, and instrument metadata (System 289).
- [ ] Writer: parsed measurement/background objects → daily NetCDF files (per site, per scan mode).
- [ ] Reader: NetCDF → typed Python objects for downstream processing.
- [ ] **S3 sync layer**: nightly offload from each site's staging directory to S3 with idempotent uploads and checksum verification. Record the S3 bucket layout decision as ADR-0004.
- [ ] Document schema in `docs/data-schema.md` (include S3 key naming convention).

### Phase 3 — SNR Post-Processing Algorithm

Goal: the core scientific contribution — correct SNR using background-check-based calibration.

- [ ] Use upstream `doppy` (in `src/doppy/`) as the algorithm engine. ECLIP implementation lives under `src/eclip/processing/` as a thin wrapper.
- [ ] Variant-specific calibration per System 289's confirmed variant (from ADR-0006).
- [ ] Validation: reproduce a figure from Vakkari et al. 2019 (e.g., Fig. 4 or Appendix A histograms) on a known dataset. **This is the acceptance test for this phase.**

### Phase 4 — Derived Products

Goal: from corrected SNR, compute scientifically interesting quantities.

- [ ] Attenuated aerosol backscatter (β) — from Stare.
- [ ] Radial velocity uncertainty (σ_vr).
- [ ] Vertical velocity variance (σ²_w) — from Stare.
- [ ] Mixing layer height (MLH) using σ²_w threshold.
- [ ] Horizontal wind retrieval from VAD scans — produces the Wind Profile product.

Each product lives in its own module with its own test suite and documentation section explaining the method and the references.

### Phase 4.5 — Cross-Source Validation (NEW)

Goal: align ECLIP retrievals in time and space with external reference datasets and produce agreement metrics.

- [ ] NYCCAS ingestion adapter (format and API: open question Q6).
- [ ] Community-sensor-network ingestion adapter (network identity: open question Q3).
- [ ] Spatiotemporal alignment module (same time window, co-located grid).
- [ ] Agreement metrics: bias, RMSE, correlation, coverage; per-hotspot confidence contribution.
- [ ] Feeds into the parity dashboard (Phase 5) and the confidence-tier methodology (ADR-0007).

### Phase 5 — Visualization, Hotspot Mapping, and Reports

Goal: the research deliverable — a way to see pollution hotspots over NYC, plus reproducible artifacts and partner-facing documents.

- [ ] Time-height plots of aerosol backscatter and σ²_w (matplotlib for publication; Plotly for interactive).
- [ ] Interactive dashboard (Dash / Streamlit / Panel — decide via ADR).
- [ ] **Candidate source list with confidence tiers** (high / medium / low). Tier assignment methodology recorded in ADR-0007.
- [ ] **Parity dashboard** — compares ECLIP retrievals against NYCCAS and community sensors in real time.
- [ ] **Reproducible notebook + cleaned dataset** — the primary research artifact. Must be runnable end-to-end by someone outside the project.
- [ ] Map view showing hotspot intensity across the two sites at a neighborhood granularity consistent with the equity framing (Section 9).
- [ ] Export functions for static figures suitable for publication.
- [ ] **Partner briefs** — concise non-technical summaries, produced at each synthesis point. Live in `reports/partner-briefs/`.

### Phase 6 — Operationalization

Goal: ECLIP runs reliably without babysitting across both sites.

- [ ] Scheduled processing (cron / Prefect / Airflow — decide via ADR).
- [ ] **Operational health pings** from each site (heartbeat + last-file-received + free-disk).
- [ ] **QC summaries**: % pass rates, deployment uptime, data-quality flagging — automated daily/weekly reports.
- [ ] **Event sign-ins and project log** — operational record-keeping artifacts.
- [ ] Monitoring and alerting for pipeline failures; on-call runbook (`docs/runbook.md`).
- [ ] Periodic syntheses: weekly roll-ups, mid-term, end-of-semester.

### Revised Timeline Proposal

The original plan allotted ~13 weeks. Added scope (two sites, S3, cross-source validation, partner briefs, education) pushes this to an estimated **18–20 weeks**. Proposed revision:

| Phase | Original | Revised | Delta & reason |
|---|---|---|---|
| 0 — Foundation | Week 1 | Week 1 | Unchanged |
| 1 — Ingestion | Weeks 2–3 | Weeks 2–4 | +1 wk: two sites, three scan modes, variant confirmation |
| 2 — Storage | Week 4 | Weeks 5–6 | +1 wk: S3 sync + schema for multi-site, multi-mode |
| 3 — SNR processing | Weeks 5–7 | Weeks 7–9 | Unchanged length |
| 4 — Derived products | Weeks 8–9 | Weeks 10–11 | Unchanged length |
| **4.5 — Cross-source validation (NEW)** | — | Weeks 12–13 | +2 wks: NYCCAS + community sensors + metrics |
| 5 — Visualization & reports | Weeks 10–12 | Weeks 14–16 | +1 wk: confidence tiers + parity dashboard + partner briefs |
| 6 — Operationalization | Week 13+ | Weeks 17–20 | +~3 wks: two-site ops health + QC automation + runbook |

This is a **proposal**; the PI should adjust against real grant milestones and the SDEVU4650 course calendar (open question Q8).

---

## 12. Repository Structure

> **ECLIP lives alongside upstream `doppy`.** This repo is a manual fork of `actris-cloudnet/doppy`. Do **not** edit `src/doppy/` or `crates/` — those are the upstream algorithm engine. All new ECLIP code goes under `src/eclip/…`.

```
doppy-main/  (repo root)
├── CLAUDE.md                   # This file — read first
├── README.md                   # ECLIP overview, install, quick-start
├── pyproject.toml              # Dependencies, tool config (inherited from upstream)
├── .pre-commit-config.yaml
├── .gitignore
├── LICENSE
│
├── src/
│   ├── doppy/                  # Upstream engine — read-only for ECLIP work
│   └── eclip/                  # ECLIP pipeline package
│       ├── __init__.py
│       ├── ingestion/          # Phase 1: file parsing, watcher, site-aware
│       │   └── README.md
│       ├── storage/            # Phase 2: NetCDF schema, local I/O, S3 sync
│       │   └── README.md
│       ├── processing/         # Phase 3: SNR correction (wraps doppy)
│       │   └── README.md
│       ├── products/           # Phase 4: derived quantities
│       │   └── README.md
│       ├── validation/         # Phase 4.5: cross-source validation
│       │   └── README.md
│       ├── visualization/      # Phase 5: plots, dashboard, parity dashboard
│       │   └── README.md
│       ├── ops/                # Phase 6: health pings, QC summaries
│       │   └── README.md
│       └── cli.py              # Command-line entry points
│
├── crates/                     # Upstream Rust crates — read-only for ECLIP work
│
├── tests/
│   ├── (upstream doppy tests)  # Untouched
│   └── eclip/
│       ├── unit/
│       ├── integration/
│       ├── regression/
│       └── fixtures/           # Small bundled sample data
│
├── docs/
│   ├── README.md
│   ├── glossary.md
│   ├── references.md
│   ├── data-schema.md
│   ├── architecture.md
│   ├── decisions/              # ADRs
│   │   ├── README.md
│   │   ├── ADR-0001-tech-stack.md
│   │   ├── ADR-0002-fork-layout.md
│   │   ├── ADR-0003-dev-tooling.md
│   │   ├── ADR-0004-storage-s3-vs-local.md       # NEW placeholder
│   │   ├── ADR-0005-license.md                   # NEW placeholder
│   │   ├── ADR-0006-streamline-variant.md        # NEW placeholder
│   │   ├── ADR-0007-confidence-tier-methodology.md # NEW placeholder
│   │   └── ADR-0008-siuc-partner-identity.md     # NEW placeholder
│   └── runbook.md
│
├── notebooks/
│   ├── README.md
│   ├── research/               # Exploratory, by researchers
│   └── student/                # SDEVU4650 assignments and teaching material
│
├── reports/                    # NEW — stakeholder-facing artifacts
│   ├── partner-briefs/         # Non-technical summaries for SBU / SIUC / NYCDOH
│   └── syntheses/              # Mid-term and end-of-semester syntheses
│
├── scripts/
│   └── README.md
│
└── data/                       # .gitignored — local data only
    ├── raw/
    ├── processed/
    └── samples/                # Small samples tracked in git
```

---

## 13. Future Work (On Top of ECLIP)

Once ECLIP's core pipeline is stable, these extensions become possible. Each is a substantial project of its own — do not scope-creep them into the core build.

### 13.1 Multi-Instrument Network

- Scale from two sites to a broader NYC network.
- Cross-site correlation analysis for pollution transport.
- Unified data portal serving all sites.

### 13.2 Integration With Other Data Sources

- **Air quality monitoring stations** beyond NYCCAS (EPA AirNow, NYC DEP sensors).
- **Satellite data** (MODIS, TROPOMI, GEMS) for spatial context.
- **Weather model reanalysis** (HRRR, ERA5) for meteorological context.
- **Traffic and emissions inventories** for source attribution.

### 13.3 Machine Learning Layer

- Automatic classification of atmospheric scenes (clear, cloudy, aerosol-laden, precipitation).
- Anomaly detection (wildfire smoke, Saharan dust, industrial plumes).
- Short-term forecasting of pollution dispersion.
- Source attribution via back-trajectory analysis combined with lidar plume structures.

### 13.4 Public-Facing Products

- Public dashboard for NYC air quality with lidar-derived context.
- API for researchers and journalists.
- Automated daily reports.

### 13.5 Scientific Extensions

- Aerosol depolarization ratio (requires cross-polarized measurements).
- Long-term NYC boundary-layer climatology.
- Event studies (heat waves, wildfire smoke, holidays).
- Comparison with global lidar networks (Cloudnet, EARLINET, MPLNET).

### 13.6 Engineering Extensions

- Real-time streaming pipeline (Kafka or similar).
- Cloud-native deployment (AWS/GCP) with auto-scaling.
- Containerization (Docker) and IaC (Terraform).
- Rigorous data provenance tracking.

---

## 14. Reference Materials

Every person or AI working on ECLIP should read, in order:

1. **This file (`CLAUDE.md`)** — ECLIP context and rules.
2. **`README.md`** — practical setup.
3. **`docs/glossary.md`** — domain vocabulary.
4. **Vakkari et al. (2019)** — core algorithm paper. DOI: 10.5194/amt-12-839-2019
5. **Manninen et al. (2016)** — predecessor algorithm. DOI: 10.5194/amt-9-817-2016
6. **`doppy` documentation** — https://github.com/actris-cloudnet/doppy
7. **`docs/architecture.md`** — system design.
8. **`docs/decisions/`** — why the codebase looks the way it does, including the ECLIP-specific ADRs 0004–0008.

---

## 15. Final Note to Claude Code

You are assisting with research software that will inform scientific conclusions about air quality in a major city, with equity and policy consequences, and that students will learn from. **Correctness matters more than speed.** **Clarity matters more than cleverness.** **Documentation matters more than concise code.**

When in doubt:
- **Ask.** Never guess at domain-specific behavior.
- **Slow down.** A confident wrong answer is worse than an unsure question.
- **Document.** Future-you will thank present-you.
- **Verify.** Run code on real or synthetic data before declaring it done.

If you ever feel pressure to skip any of the rules above, stop and ask the user to confirm. Shortcuts in scientific software cause silent, hard-to-detect bugs that can invalidate months of work and mislead the people ECLIP is supposed to serve.
