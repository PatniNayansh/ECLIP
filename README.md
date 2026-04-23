# Doppy – Doppler wind lidar processing

> **Note:** This repository is an unofficial fork of [actris-cloudnet/doppy](https://github.com/actris-cloudnet/doppy) by Niko Leskinen / ACTRIS Cloudnet. It was created manually (rather than via GitHub's fork feature) to serve as the starting point for **ECLIP** — a framework currently under development at the EFPL lab, Columbia University.

[![CI](https://github.com/actris-cloudnet/doppy/actions/workflows/ci.yml/badge.svg)](https://github.com/actris-cloudnet/doppy/actions/workflows/ci.yml)
[![PyPI version](https://badge.fury.io/py/doppy.svg)](https://badge.fury.io/py/doppy)

---

## ECLIP Overview

**Read [`CLAUDE.md`](CLAUDE.md) before contributing to ECLIP.** It is the single source of truth
for project context, ground rules, coding standards, and the full build plan.

**ECLIP** (full name TBD — see Q1 in [`docs/decisions/README.md`](docs/decisions/README.md)) is a
Doppler-lidar data pipeline for **mapping urban air-pollution hotspots across the New York
metropolitan area**, developed at the [Environmental Fluid Dynamics and Atmospheric Physics Lab
(EFPL)](https://efpl.engineering.columbia.edu/) at Columbia University. The project is equity-aware:
detection granularity and public-facing products are designed to surface environmental-justice
concerns and support community organizations and public-health stakeholders.

ECLIP operates two 24/7 Halo Photonics StreamLine-CR (System 289) lidar measurement sites across
NYC (locations TBD — see Q2). Raw lidar files are ingested, corrected using the Vakkari et al.
(2019) SNR post-processing algorithm, stored in NetCDF locally and synced nightly to AWS S3, and
turned into derived products (aerosol backscatter, mixing layer height, horizontal wind profiles).
Retrievals are cross-validated against NYCCAS and community sensor networks, and results are served
through an interactive dashboard with per-detection confidence tiers and non-technical partner briefs.

ECLIP is co-designed with Stony Brook University (SBU), SIUC (identity TBD — see Q4), and the
NYC Department of Health (NYCDOH). It is tied to Columbia course **SDEVU4650**.

### Repository layout

| Path | Contents |
|---|---|
| `src/doppy/` | Upstream algorithm engine — **read-only for ECLIP work** |
| `src/eclip/` | ECLIP pipeline (ingestion → storage → processing → products → validation → visualization → ops) |
| `docs/` | Glossary, references, architecture, ADRs, runbook |
| `tests/eclip/` | Unit / integration / regression test suites for ECLIP |
| `notebooks/` | `research/` (exploratory) and `student/` (SDEVU4650 assignments) |
| `reports/` | `partner-briefs/` and `syntheses/` for stakeholder communication |
| `data/` | Local data staging — `.gitignored` except `data/samples/` |

### Quick start for ECLIP contributors

- TODO: install instructions (Phase 0 — tooling not yet wired; see ADR-0003)
- TODO: run the test suite (`pytest tests/eclip/`)
- TODO: request sample `.hpl` + `Background_*.txt` files from the lab (see Q11)
- TODO: confirm open questions Q1–Q12 with the PI before starting Phase 1
- See [`docs/glossary.md`](docs/glossary.md) for domain vocabulary
- See [`docs/decisions/`](docs/decisions/) for all architecture decisions and the open-questions log

---

## Upstream doppy

Everything below this line is the original `doppy` documentation. These usage examples show how to
call the upstream algorithm engine directly. ECLIP wraps these calls inside `src/eclip/processing/`.

### Products

- Stare: [src](https://github.com/actris-cloudnet/doppy/blob/main/src/doppy/product/stare.py), [Cloudnet examples](https://cloudnet.fmi.fi/search/visualizations?experimental=true&product=doppler-lidar&dateFrom=2024-06-05&dateTo=2024-06-05)
- Wind: [src](https://github.com/actris-cloudnet/doppy/blob/main/src/doppy/product/wind.py), [Cloudnet examples](https://cloudnet.fmi.fi/search/visualizations?experimental=true&product=doppler-lidar-wind&dateFrom=2024-06-05&dateTo=2024-06-05)

### Instruments

- HALO Photonics Streamline lidars (stare, wind)
- Leosphere WindCube WLS200S (wind)
- Leosphere WindCube WLS70 (wind)

### Install

```sh
pip install doppy
```

### Usage

#### Stare

```python
import doppy

stare = doppy.product.Stare.from_halo_data(
    data=LIST_OF_STARE_FILE_PATHS,
    data_bg=LIST_OF_BACKGROUND_FILE_PATHS,
)

stare.write_to_netcdf(FILENAME)
```

#### Stare with depolarisation

```python
import doppy

stare_depol = doppy.product.StareDepol.from_halo_data(
    co_data=LIST_OF_STARE_CO_FILE_PATHS,
    co_data_bg=LIST_OF_BACKGROUND_CO_FILE_PATHS,
    cross_data=LIST_OF_STARE_CROSS_FILE_PATHS,
    cross_data_bg=LIST_OF_BACKGROUND_CROSS_FILE_PATHS,
)

stare_depol.write_to_netcdf(FILENAME)
```

#### Wind

```python
import doppy

wind = doppy.product.Wind.from_halo_data(
    data=LIST_OF_WIND_SCAN_HPL_FILES,
)

# You can also pass instrument azimuth offset in degrees as an option
wind = doppy.product.Wind.from_halo_data(
    data=LIST_OF_WIND_SCAN_HPL_FILES,
    options=doppy.product.wind.Options(azimuth_offset_deg=30),
)

# For windcube wls200s use
wind = doppy.product.Wind.from_windcube_data(
    data=LIST_OF_VAD_NETCDF_FILES,
)

# For windcube wls70 use
wind = doppy.product.Wind.from_wls70_data(
    data=LIST_OF_RTD_FILES,
)

wind.write_to_netcdf(FILENAME)
```

#### Raw files

```python
import doppy

# Halo
raws_hpl = doppy.raw.HaloHpl.from_srcs(LIST_OF_HPL_FILES)
raws_bg = doppy.raw.HaloBg.from_srcs(LIST_OF_BACKGROUND_FILES)
raw_system_params = doppy.raw.HaloSysParams.from_src(SYSTEM_PARAMS_FILENAME)

# Windcube WLS200S
raws_wls200s = doppy.raw.WindCube.from_vad_or_dbs_srcs(LIST_OF_VAD_NETCDF_FILES)

# Windcube WLS70
raws_wls70 = doppy.raw.Wls70.from_srcs(LIST_OF_RTD_FILES)
```
