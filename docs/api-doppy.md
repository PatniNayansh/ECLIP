# doppy API Reference for ECLIP

This document describes every public `doppy` function and class that ECLIP code calls.
It is a reference document, not inline documentation — the authoritative source is the
upstream source code in `src/doppy/` (read-only for ECLIP work).

**Why this file exists:** ECLIP must not import `doppy` internals or rely on undocumented
behavior. This document pins the interface contract so that ECLIP code and doppy can be
reasoned about independently. If an upstream change breaks one of these signatures, that
is an ADR-level event.

**Upstream source:** https://github.com/actris-cloudnet/doppy

---

## Raw data readers (`doppy.raw`)

### `HaloHpl.from_srcs(data)`

Parses one or more Halo `.hpl` measurement files into a list of `HaloHpl` objects.

```python
from doppy.raw import HaloHpl

raws: list[HaloHpl] = HaloHpl.from_srcs(data)
```

**Parameters:**
- `data` — `Sequence[str | bytes | Path | BufferedIOBase]` — paths, raw bytes, or
  file-like objects for `.hpl` files. Accepts mixed types in the same list.

**Returns:** `list[HaloHpl]` — one object per successfully parsed file. Files that fail
parsing are skipped with a `logging.WARNING`; they do not raise an exception.

**`HaloHpl` fields:**

| Field | dtype | shape | Units | Notes |
|---|---|---|---|---|
| `header` | `HaloHplHeader` | — | — | Instrument metadata from file header |
| `time` | `datetime64` | `(time,)` | UTC | Timestamp of each ray |
| `radial_distance` | `float64` | `(range,)` | m | Range gate centre distances |
| `azimuth` | `float64` | `(time,)` | degrees | Beam azimuth angle |
| `elevation` | `float64` | `(time,)` | degrees | Beam elevation angle |
| `pitch` | `float64 \| None` | `(time,)` | degrees | Platform pitch, if recorded |
| `roll` | `float64 \| None` | `(time,)` | degrees | Platform roll, if recorded |
| `radial_velocity` | `float64` | `(time, range)` | m s⁻¹ | Positive = away from instrument |
| `intensity` | `float64` | `(time, range)` | — | Raw SNR + 1 (linear) |
| `beta` | `float64` | `(time, range)` | m⁻¹ sr⁻¹ | Attenuated backscatter |
| `spectral_width` | `float64 \| None` | `(time, range)` | m s⁻¹ | Only if recorded by instrument |

**Source:** `src/doppy/raw/halo_hpl.py` — `HaloHpl.from_srcs()`

---

### `HaloBg.from_srcs(data)`

Parses Halo background check files (`Background_ddmmyy-HHMMSS.txt`).

```python
from doppy.raw import HaloBg

bgs: list[HaloBg] = HaloBg.from_srcs(data)
```

**Parameters:**
- `data` — `Sequence[str | bytes | Path | BufferedIOBase | tuple[bytes, str] | tuple[BufferedIOBase, str]]`
  — paths or (bytes, filename) pairs. The filename is needed to extract the timestamp
  embedded in the filename.

**Returns:** `list[HaloBg]`

**Source:** `src/doppy/raw/halo_bg.py`

---

### `HaloSysParams.from_src(data)`

Parses the system parameters file (single file, not a list).

```python
from doppy.raw import HaloSysParams

params: HaloSysParams = HaloSysParams.from_src(SYSTEM_PARAMS_FILENAME)
```

**Parameters:**
- `data` — `str | Path | bytes | BufferedIOBase`

**Returns:** `HaloSysParams` — instrument configuration constants.

**Source:** `src/doppy/raw/halo_sys_params.py`

---

### `WindCube.from_vad_or_dbs_srcs(data)`

Parses Leosphere WindCube WLS200S VAD or DBS NetCDF files.

```python
from doppy.raw import WindCube

raws = WindCube.from_vad_or_dbs_srcs(LIST_OF_VAD_NETCDF_FILES)
```

**Parameters:**
- `data` — `Sequence[str | Path | bytes | BufferedIOBase]`

**Returns:** list of `WindCube` objects.

**Source:** `src/doppy/raw/windcube.py`

---

### `Wls70.from_srcs(data)`

Parses Leosphere WindCube WLS70 `.rtd` binary files.

```python
from doppy.raw import Wls70

raws = Wls70.from_srcs(LIST_OF_RTD_FILES)
```

**Source:** `src/doppy/raw/wls70.py`

---

## Products (`doppy.product`)

### `Stare.from_halo_data(data, data_bg, ...)`

Computes the Stare product (aerosol backscatter + radial velocity) from Halo raw files,
applying background correction and noise masking.

```python
from doppy.product import Stare
from doppy import options

stare: Stare = Stare.from_halo_data(
    data=LIST_OF_STARE_FILE_PATHS,
    data_bg=LIST_OF_BACKGROUND_FILE_PATHS,
    bg_correction_method=options.BgCorrectionMethod.FIT,       # default
    noise_mask_method=options.NoiseMaskMethod.INTENSITY_AND_VELOCITY,  # default
)
```

**Parameters:**

| Parameter | Type | Default | Description |
|---|---|---|---|
| `data` | `Sequence[str \| Path \| bytes \| BufferedIOBase]` | required | Stare `.hpl` files |
| `data_bg` | `Sequence[str \| Path \| tuple[bytes,str] \| ...]` | required | Background `.txt` files |
| `bg_correction_method` | `options.BgCorrectionMethod` | `FIT` | `FIT`, `MEAN`, or `PRE_COMPUTED` |
| `noise_mask_method` | `options.NoiseMaskMethod` | `INTENSITY_AND_VELOCITY` | `INTENSITY_AND_VELOCITY` or `INTENSITY_ONLY` |

**Returns:** `Stare`

**`Stare` fields:**

| Field | dtype | shape | Units |
|---|---|---|---|
| `time` | `datetime64` | `(time,)` | UTC |
| `radial_distance` | `float64` | `(range,)` | m |
| `elevation` | `float64` | `(time,)` | degrees |
| `beta` | `float64` | `(time, range)` | m⁻¹ sr⁻¹ |
| `snr` | `float64` | `(time, range)` | dimensionless |
| `radial_velocity` | `float64` | `(time, range)` | m s⁻¹ |
| `mask_beta` | `bool` | `(time, range)` | True = masked (bad) |
| `mask_radial_velocity` | `bool` | `(time, range)` | True = masked (bad) |
| `wavelength` | `float` | scalar | m |
| `system_id` | `str` | scalar | — |
| `ray_info` | `RayAccumulationTime \| PulsesPerRay` | scalar | s or count |

**Output:** call `stare.write_to_netcdf(FILENAME)` to write CF-compliant NetCDF.

**Source:** `src/doppy/product/stare.py` — `Stare.from_halo_data()`

---

### `StareDepol.from_halo_data(co_data, co_data_bg, cross_data, cross_data_bg)`

Computes Stare + depolarization ratio from co-polarized and cross-polarized Halo files.

```python
from doppy.product import StareDepol

stare_depol = StareDepol.from_halo_data(
    co_data=LIST_OF_STARE_CO_FILE_PATHS,
    co_data_bg=LIST_OF_BACKGROUND_CO_FILE_PATHS,
    cross_data=LIST_OF_STARE_CROSS_FILE_PATHS,
    cross_data_bg=LIST_OF_BACKGROUND_CROSS_FILE_PATHS,
)
```

**Returns:** `StareDepol` — extends `Stare` with `beta_cross`, `depolarisation`, and
`polariser_bleed_through` fields.

**Note for ECLIP:** System 289 cross-polarization capability is unconfirmed — see Q5.

**Source:** `src/doppy/product/stare_depol.py`

---

### `Wind.from_halo_data(data, options)`

Computes the Wind product (3D wind vectors) from Halo VAD scan files.

```python
from doppy.product import Wind
from doppy.product.wind import Options

wind: Wind = Wind.from_halo_data(
    data=LIST_OF_WIND_SCAN_HPL_FILES,
    options=Options(azimuth_offset_deg=None),  # degrees; None = no correction
)
```

**Parameters:**
- `data` — VAD `.hpl` files (azimuth must vary; function filters out non-wind rays)
- `options` — `Options(azimuth_offset_deg: float | None)` — apply if instrument has a
  known azimuth mounting offset

**Returns:** `Wind`

**`Wind` fields:**

| Field | dtype | shape | Units |
|---|---|---|---|
| `time` | `datetime64` | `(time,)` | UTC |
| `height` | `float64` | `(height,)` | m AGL |
| `zonal_wind` (u) | `float64` | `(time, height)` | m s⁻¹ |
| `meridional_wind` (v) | `float64` | `(time, height)` | m s⁻¹ |
| `vertical_wind` (w) | `float64` | `(time, height)` | m s⁻¹ |
| `mask` | `bool` | `(time, height)` | True = masked |

**Computed properties** (cached, not stored fields):
- `wind.horizontal_wind_speed` — `sqrt(u² + v²)`, m s⁻¹
- `wind.horizontal_wind_direction` — meteorological convention (0° = North), degrees

**Output:** call `wind.write_to_netcdf(FILENAME)`.

**Source:** `src/doppy/product/wind.py` — `Wind.from_halo_data()`

---

### `Turbulence.from_winds(vert, hori, options)`

Computes turbulent kinetic energy dissipation rate (ε) from vertical and horizontal wind
inputs using the Kolmogorov inertial sub-range method.

```python
from doppy.product.turbulence import Turbulence, Options, VerticalWind, HorizontalWind

turbulence: Turbulence = Turbulence.from_winds(
    vert=VERTICAL_WIND_OBJECT,
    hori=HORIZONTAL_WIND_OBJECT,
    options=Options(
        ray_accumulation_time=SECONDS,  # required — from instrument config
        period=600,                     # window length in seconds (default 600)
        beam_divergence=33e-6,          # radians (default, per Vakkari)
    ),
)
```

**Parameters:**
- `vert` — `VerticalWind(time, height, w, mask)` — from Stare radial velocity
- `hori` — `HorizontalWind(time, height, V)` — from Wind product
- `options` — `Options` — must set `ray_accumulation_time` from instrument metadata

**Returns:** `Turbulence` — `turbulent_kinetic_energy_dissipation_rate` in m² s⁻³, with mask.

**Source:** `src/doppy/product/turbulence.py` — `Turbulence.from_winds()`

---

## Options and enums (`doppy.options`)

| Name | Values | Used in |
|---|---|---|
| `BgCorrectionMethod` | `FIT`, `MEAN`, `PRE_COMPUTED` | `Stare.from_halo_data()` |
| `BgFitMethod` | `LIN`, `EXP`, `EXPLIN` | internal to background correction |
| `NoiseMaskMethod` | `INTENSITY_AND_VELOCITY`, `INTENSITY_ONLY` | `Stare.from_halo_data()` |

**Source:** `src/doppy/options.py`

---

## Exceptions (`doppy.exceptions`)

| Exception | When raised |
|---|---|
| `doppy.exceptions.NoDataError` | No valid data found in input files |
| `doppy.exceptions.RawParsingError` | A raw file cannot be parsed (logged as WARNING in `from_srcs`) |

ECLIP code should catch `NoDataError` at ingestion boundaries and record it as a QC event.

**Source:** `src/doppy/exceptions.py`
