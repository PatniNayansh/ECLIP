# ECLIP Glossary

Plain-language definitions of every domain term used in ECLIP code, documentation, and
partner communications. Update this file whenever a new term is introduced in source code
or a new open question resolves a definition.

Terms are grouped thematically. Within each group they are ordered from most fundamental
to most derived.

---

## Instrument and measurement basics

### Range gate
A discrete altitude slice sampled by the lidar. System 289 produces approximately 400 range
gates per profile, each roughly 30 m thick, stacked from near ground level to ~12 km.
- **Units:** metres (range from instrument)
- **Symbol:** none standard; indexed as `r` in code
- **Source:** Halo Photonics StreamLine hardware manual (TODO: confirm exact gate thickness for System 289 — see Q5)

### Measurement profile
A single laser shot's worth of data: one value per range gate for each measured quantity
(intensity, radial velocity, beta). The lidar fires many shots per second; profiles are
averaged on-board before being written to `.hpl` files.
- **Units:** depends on quantity (see individual entries below)
- **Source:** doppy upstream — `HaloHpl` dataclass in `src/doppy/raw/halo_hpl.py`

### Background check
A periodic (typically hourly) calibration measurement in which the lidar stares at a
direction known to have no real atmospheric signal. The returned intensity represents the
instrument's electronic noise floor. Used by the Vakkari et al. (2019) algorithm to
characterise and remove systematic noise.
- **Cadence:** hourly (configurable on StreamLine instruments)
- **File format:** `Background_ddmmyy-HHMMSS.txt` (Halo format)
- **Source:** Vakkari et al. 2019, Section 2.1; doppy `HaloBg` in `src/doppy/raw/halo_bg.py`

### SNR (Signal-to-Noise Ratio)
The ratio of the atmosphere-scattered signal to the instrument's noise floor, expressed in
linear units or dB. The raw SNR reported by the StreamLine's on-board software is the
primary input to the Vakkari post-processing step.
- **Units:** dimensionless (linear) or dB (log scale)
- **Symbol:** SNR or SNR₂ (after Vakkari correction)
- **Detection limit (corrected):** approximately −32 dB (Vakkari et al. 2019)
- **Source:** Vakkari et al. 2019, Eq. (1–4)

### Aerosol backscatter coefficient (β)
The fraction of emitted laser energy that is scattered directly back to the detector per
unit range, per unit solid angle, per unit volume of air. Encodes particulate concentration
and particle size distribution. The primary quantity ECLIP uses for pollution mapping.
- **Units:** m⁻¹ sr⁻¹
- **Symbol:** β (beta)
- **Source:** doppy `Stare.beta` — `src/doppy/product/stare.py`

### Attenuated backscatter
The aerosol backscatter coefficient as measured by the lidar, uncorrected for signal
attenuation caused by the atmosphere itself (water vapour, optically thick cloud layers).
For thin aerosol and clear-sky conditions the attenuation correction is negligible. For
ECLIP's urban near-surface focus it is a good approximation of true β.
- **Units:** m⁻¹ sr⁻¹
- **Symbol:** β_att
- **Source:** TODO — confirm whether doppy applies attenuation correction (see CLAUDE.md §4.2)

### Radial velocity
The component of wind speed along the lidar beam axis, measured via the Doppler frequency
shift of back-scattered light. Positive = motion away from the instrument.
- **Units:** m s⁻¹
- **Symbol:** v_r
- **Source:** doppy `Stare.radial_velocity` — `src/doppy/product/stare.py`

### Radial velocity uncertainty (σ_vr)
The standard deviation of radial velocity estimates in a given range gate over a short
time window. Used to identify gates with high noise and to derive turbulence metrics.
- **Units:** m s⁻¹
- **Symbol:** σ_vr
- **Source:** TODO — derived product, Phase 4

### Vertical velocity variance (σ²_w)
The temporal variance of the vertical (radial) velocity measured in Stare mode. Key
indicator of atmospheric turbulence and mixing layer activity.
- **Units:** m² s⁻²
- **Symbol:** σ²_w
- **Source:** TODO — derived product, Phase 4; Lenschow et al. (1994) method

### Depolarization ratio
The ratio of cross-polarized to co-polarized backscatter. Distinguishes particle types:
liquid droplets (low ratio) vs. ice crystals or non-spherical aerosols (high ratio).
Requires a cross-polarized receiver channel, which System 289 may or may not have.
- **Units:** dimensionless
- **Symbol:** δ
- **Source:** TODO — confirm whether System 289 has a cross-channel (see Q5)

---

## Scan modes and products

### VAD (Velocity Azimuth Display)
A scan mode in which the lidar rotates 360° in azimuth at a fixed elevation angle,
tracing a cone in the sky. Fitting a sinusoid to the Doppler velocities measured around
the cone recovers the full horizontal wind vector (speed and direction) at each height.
- **Elevation angle:** typically 60°–75° for wind retrieval
- **Output:** horizontal wind speed and direction vs. height (see Wind Profile)
- **Source:** Browning & Wexler (1968); doppy `Wind.from_halo_data()` — `src/doppy/product/wind.py`

### Stare
A scan mode in which the lidar points straight up (elevation = 90°) continuously.
Produces a time-height curtain of backscatter and vertical velocity.
- **Primary inputs for:** mixing layer height, turbulence (σ²_w), aerosol backscatter (β)
- **Source:** doppy `Stare.from_halo_data()` — `src/doppy/product/stare.py`

### Wind Profile
A **derived product**, not a raw scan mode. The result of processing a VAD scan through
the wind retrieval algorithm: a single vertical profile of horizontal wind speed and
direction vs. height, averaged over one VAD rotation.
- **Produced by:** ECLIP Phase 4 (`src/eclip/products/`)
- **Source:** doppy `Wind` dataclass — `src/doppy/product/wind.py`

### Mixing layer height (MLH)
The altitude of the atmospheric boundary layer top — the height below which surface-emitted
pollutants are actively mixed. Derived from σ²_w or β profiles using a threshold method.
A key output for pollution hotspot attribution.
- **Units:** metres above ground level (m AGL)
- **Symbol:** MLH or z_i
- **Source:** TODO — exact algorithm TBD in Phase 4; Seibert et al. (2000) survey

---

## StreamLine instrument variants

### StreamLine (base model)
Halo Photonics entry-level continuous-wave / pulsed Doppler lidar. Characterised in
Vakkari et al. (2019) for its specific amplifier noise behavior. System 289 may or may not
map to this variant — see Q5.

### StreamLine Pro
Upgraded variant with improved detector sensitivity and dynamic range. Different amplifier
noise characteristics than the base StreamLine — Vakkari et al. calibration coefficients
differ. See Q5.

### StreamLine XR
Extended-range variant. Highest sensitivity and range. Different calibration again. See Q5.

### StreamLine-CR (System 289 branded name)
The Lumibird-branded name for one of the above StreamLine variants. The exact mapping to
Vakkari's classification is **open question Q5** and must be confirmed before Phase 3
calibration.
- **System ID:** 289
- **Vendor:** Lumibird (Halo Photonics OEM)
- **Source:** CLAUDE.md §3

---

## Validation and quality

### NYCCAS (New York City Community Air Survey)
NYCDOH's network of neighbourhood air-quality monitoring stations across the five boroughs,
measuring PM2.5, NO2, SO2, and other pollutants at street level. Used by ECLIP as an
independent reference dataset for cross-source validation.
- **Operator:** NYC Department of Health (NYCDOH)
- **Access method:** TODO — public download / API / direct feed (see Q6)
- **Source:** CLAUDE.md §6

### Community sensor network
A network of low-cost air-quality sensors (likely PurpleAir or similar) deployed across
NYC neighbourhoods, providing high-spatial-density but lower-accuracy PM2.5 data.
- **Network identity:** TODO — confirm which network (see Q3)
- **Source:** CLAUDE.md §6

### Parity dashboard
An interactive comparison view showing ECLIP lidar retrievals side-by-side with NYCCAS
and community-sensor readings for the same time and location. Produced in Phase 5.
- **Purpose:** visual validation and trust-building with non-scientist stakeholders
- **Source:** CLAUDE.md §1.4, §11 Phase 5

### Confidence tier
A three-level label (high / medium / low) assigned to each detected pollution hotspot,
encoding how well-corroborated the detection is across ECLIP, NYCCAS, and the community
sensor network. Methodology recorded in ADR-0007 (placeholder).
- **Levels:** high / medium / low
- **Source:** CLAUDE.md §2.3, §11 Phase 4.5–5

### Cross-source validation
The activity of comparing ECLIP lidar retrievals against NYCCAS and community-sensor data
in the same time window and spatial footprint. Produces agreement metrics (bias, RMSE,
correlation, coverage) that feed the parity dashboard and confidence tiers.
- **Implemented in:** `src/eclip/validation/` — Phase 4.5
- **Source:** CLAUDE.md §6, §11 Phase 4.5

---

## Operational and communication terms

### Partner brief
A concise, non-technical summary of ECLIP findings written for non-scientist stakeholders
(SBU, SIUC, NYCDOH, community organizations). Produced at each synthesis point (mid-term,
end-of-semester, and on request). Lives in `reports/partner-briefs/`.
- **Format:** TODO — one-pager vs. slide deck (see Q12)
- **Source:** CLAUDE.md §7, §11 Phase 5

### Site ID
A short identifier (e.g., `site_A`, `site_B`) tagging every raw file, NetCDF record, and
derived product to the measurement site it came from. Required because ECLIP operates two
concurrent 24/7 sites.
- **Values:** TODO — depends on site locations (see Q2)
- **Source:** CLAUDE.md §1.4, §5

### QC (Quality Control)
Automated checks applied to raw and processed data to flag or reject profiles that fail
scientific acceptability criteria (e.g., insufficient SNR, instrument errors, missing
background files). QC pass rates are tracked as an operational metric.
- **Source:** CLAUDE.md §2.2, §11 Phase 6
