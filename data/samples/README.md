# data/samples/

Small sample lidar data files tracked in git for use in ECLIP tests and notebooks.
Every file here must stay small (< 1 MB per file) and must not contain sensitive
site or personal information.

These files are symlinked or copied into `tests/eclip/fixtures/` for test use.

## Contents

TODO — no sample files yet. Request a small bundle from the lab covering all three
scan modes (VAD, Stare, background check) for System 289 (open question Q11).

## Naming convention

```
<scan_mode>_<site_id>_<YYYYMMDD>.<ext>
```
Examples:
- `stare_site_a_20250601.hpl`
- `vad_site_a_20250601.hpl`
- `background_site_a_20250601.txt`
