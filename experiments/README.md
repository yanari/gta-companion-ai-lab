# experiments/

One folder per experiment: `<id>_<name>/`, for example `e01_banner_vlm/`.

Each folder holds the scripts, the tests (`test_*.py`) and `results/` with aggregated metrics. An experiment never imports code from another one (see `docs/ARCHITECTURE.md`).

Each experiment's documentation lives in `docs/experiments/`.

Still empty: E01-A starts in its own session.
