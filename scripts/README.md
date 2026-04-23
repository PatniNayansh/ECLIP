# scripts/

Ad-hoc utility scripts that do not belong in the main `src/eclip/` pipeline. Examples:
one-off data migrations, local development helpers, deployment setup, manual re-processing
runs, and diagnostic tools.

Scripts here are **not production code** — they are not tested, not type-checked, and not
expected to be stable across pipeline versions. If a script proves broadly useful, graduate
it to `src/eclip/cli.py` or a proper module with tests.

## Conventions

- One script per file. Filename should describe what it does: `reprocess_site_a_june.py`.
- Every script starts with a docstring: what it does, when to use it, required env vars
  or arguments, and any side effects (e.g., "writes to S3").
- Add a one-line entry to this README for every script added.
- Do not hardcode credentials, bucket names, or site paths — read from environment
  variables or a config file.

## Contents

TODO — no scripts yet.
