"""
ECLIP command-line interface.

Entry point for running ECLIP pipeline stages from the terminal. Each subcommand
maps to one pipeline phase (ingestion, processing, etc.). Implemented in Phase 6
once all pipeline stages are stable.

Usage (future):
    eclip ingest --site site_a --date 2025-06-01
    eclip process --site site_a --date 2025-06-01
    eclip sync --site site_a
    eclip status

See CLAUDE.md §11 Phase 6 for the full operationalization plan.
"""


def main() -> None:
    """Entry point for the `eclip` CLI command.

    Prints a placeholder message until the CLI is implemented in Phase 6.

    Returns:
        None
    """
    print("eclip CLI — not yet implemented")
    print("See CLAUDE.md §11 for the build plan and phase schedule.")


if __name__ == "__main__":
    main()
