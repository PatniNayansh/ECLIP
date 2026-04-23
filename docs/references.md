# ECLIP References

Annotated list of every paper, dataset, codebase, and external resource that ECLIP
depends on or should be read alongside. Add a new entry whenever code or documentation
cites a source not already listed here.

Format: full citation → one-line relevance note → DOI / URL.

---

## Core algorithm papers

### Vakkari et al. (2019)
Vakkari, V., Manninen, A. J., De Leeuw, G., Schallhart, B., and Mayer, J.-M.:
"A novel post-processing algorithm for Halo Doppler lidars,"
*Atmospheric Measurement Techniques*, 12, 839–852.
- **Relevance:** The primary scientific contribution of ECLIP. Defines the SNR
  post-processing algorithm that improves detection sensitivity by ≥5×, pushing the limit
  to −32 dB. ECLIP Phase 3 implements and operationalizes this algorithm.
- **DOI:** [10.5194/amt-12-839-2019](https://doi.org/10.5194/amt-12-839-2019)

### Manninen et al. (2016)
Manninen, A. J., O'Connor, E. J., Vakkari, V., and Petäjä, T.:
"A generalised background correction algorithm for a Halo Doppler lidar and its
application to data from Finland,"
*Atmospheric Measurement Techniques*, 9, 817–827.
- **Relevance:** Predecessor to Vakkari 2019. Defines the background-correction method
  that Vakkari 2019 extends. Needed for Phase 3 to understand the baseline approach.
- **DOI:** [10.5194/amt-9-817-2016](https://doi.org/10.5194/amt-9-817-2016)

---

## Upstream codebase

### doppy (actris-cloudnet)
Leskinen, N. et al.: *doppy — Doppler wind lidar processing library.*
ACTRIS Cloudnet. Python + Rust.
- **Relevance:** The algorithm engine this repo forks. ECLIP calls `doppy` for raw
  parsing (Rust), SNR correction, and product generation. Do not edit `src/doppy/` or
  `crates/` — see ADR-0002 and `docs/api-doppy.md` for the interface we use.
- **URL:** [https://github.com/actris-cloudnet/doppy](https://github.com/actris-cloudnet/doppy)

---

## Validation datasets

### NYCCAS (New York City Community Air Survey)
NYC Department of Health (NYCDOH): *New York City Community Air Survey.*
Ongoing neighbourhood air-quality monitoring network across the five NYC boroughs.
Measures PM2.5, NO2, SO2, and other pollutants.
- **Relevance:** Primary independent reference dataset for ECLIP cross-source validation
  (Phase 4.5). Also the data source for NYCDOH as a co-design partner.
- **Access method:** TODO — public download / API / direct feed from NYCDOH (see Q6)
- **URL:** [https://www.nyc.gov/site/doh/data/data-sets/air-quality-nyc-community-air-survey.page](https://www.nyc.gov/site/doh/data/data-sets/air-quality-nyc-community-air-survey.page)

### Community sensor network
Low-cost air-quality sensor network (likely PurpleAir or similar) providing
high-spatial-density PM2.5 data across NYC neighbourhoods.
- **Relevance:** Secondary validation dataset for Phase 4.5. Complements NYCCAS by
  providing denser spatial coverage.
- **Network identity:** TODO — confirm which network is being used (see Q3)
- **URL:** TODO — see Q3

---

## Standards and conventions

### CF Conventions for climate and forecast metadata
Eaton, B. et al.: *NetCDF Climate and Forecast (CF) Metadata Conventions*, version 1.11.
- **Relevance:** ECLIP stores all processed data in CF-compliant NetCDF files. Variable
  names, units, coordinate definitions, and attribute conventions must follow CF where
  possible.
- **URL:** [http://cfconventions.org/](http://cfconventions.org/)

---

## TODO

- Add Browning & Wexler (1968) — VAD wind retrieval method, needed for Phase 4
- Add Lenschow et al. (1994) — vertical velocity variance method, needed for Phase 4
- Add Seibert et al. (2000) — mixing layer height methods survey, needed for Phase 4
- Add Halo Photonics StreamLine hardware manual — System 289 specs, needed for Phase 1
- Add CF Conventions DOI once confirmed
- Add PurpleAir / community sensor network citation once Q3 is resolved
