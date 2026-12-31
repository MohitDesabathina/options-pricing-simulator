# Measurements

Run .venv/Scripts/python.exe scripts/measure.py with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1. See docs/raw.json for all sample durations, Python, NumPy and hardware metadata. Linear percentiles exclude startup and browser rendering.

30 warmed runs of four resolution levels and five exercise/path variants. 12,000 paths in each monthly sample, seeds 0–29. One warmup excluded. Linear p50 49.46 ms, p95 80.76 ms and p99 101.17 ms.

The measurement script overwrites the [committed sample](docs/raw.json). Run it in a separate working copy to preserve the original measurements for comparison.
