# MetPy Cookbook

<!-- ZQM-START -->
<!-- markdownlint-disable MD033 -->
<p align="center">
  <strong>ZQM Computing — Geospatial Engineering & Scientific Computing</strong><br>
  <a href="https://github.com/ZQM-Computing">ZQM Computing</a>
</p>
<!-- markdownlint-enable MD033 -->
<!-- ZQM-END -->

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)


## Purpose and scope

A **MetPy cookbook** — meteorological calculations on gridded data. Queued in wave-11 (per-node adds). Patterns are planned from the design, not yet from fleet runs. It is intended for Developers who analyze weather and gridded atmospheric data in Python. Validate each pattern against your own data, software versions, and operating environment before adopting it.

Developers who analyze weather and gridded atmospheric data in Python.

## Status

**Status:** Active, public — first pattern pass landed. The offline pattern below is runnable; live-tool passes remain planned.

**What this repository is:** MetPy patterns — see the table below.

**What it contributes:** Part of the ZQM Computing geospatial portfolio. The umbrella index for the series is [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks).

**Standing:** This repository is maintained independently. Automated checks cover only the paths and environments configured in its workflows; they do not establish production readiness or operational certification.

## Installation

See [docs/installation.md](docs/installation.md) for clean-environment setup, verification, and optional live-tool prerequisites.

See also [Units, calculations, and gridded data](docs/units-calculations-and-gridded-data.md) for workflow, configuration, validation, and failure-mode guidance.

## Prerequisites

None of the items below are required for the offline pattern; they apply to live-tool passes.

- MetPy in the fleet Python environment
- Python 3.11+
- A gridded dataset (e.g., GFS subset)

## Quickstart

The offline fixture pattern is the runnable entry point. Run it from the repository root:

```bash
python examples/pattern.py
```

## Examples / Patterns

### Patterns

One offline pattern is runnable now. It uses bundled fixture data; no credentials, network calls, or upstream binaries are required.

| # | Example | What it demonstrates | Status |
|---|---------|----------------------|--------|
| 01 | `examples/pattern.py` | Compute dew point from temperature and relative humidity using the Magnus formula. | Runnable offline with bundled fixture |
| 02+ | planned live-tool passes | Documented in the original roadmap notes | Not written |
### Repository layout

```text
metpy-cookbook/
├── examples/          # runnable offline pattern
├── tests/             # stdlib unittest checks
├── README.md
└── LICENSE
```

## Validation

### Offline checks

Run from the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

## Coordinate reference systems and spatial semantics

This README does not establish one repository-wide CRS/SRID, axis order, or unit convention. Each spatial example must document its input/output CRS, units, axis order, and transformation behavior before use.

## Data provenance and licensing

The offline dew-point example uses bundled fixture values. The README does not identify a redistributable external dataset; review any future input-data terms separately.

The pattern contains original MIT code only; the upstream tool keeps its own license and is not bundled here.

## Performance and operational limits

No representative performance benchmark, capacity guarantee, or production workload limit is established by this README. Validate memory, storage, network, and dataset-scale requirements in the target environment.

## Security

Do not commit credentials, private datasets, tokens, or sensitive operational configuration. Review authentication, network exposure, and least-privilege settings before using any live-tool or service-backed pattern. This README does not certify production security.

## Relationships

- [rasterio-cookbook](https://github.com/ZQM-Computing/rasterio-cookbook) — Raster reads, windows, reprojection, and COG pairing in Python
- [cog-cookbook](https://github.com/ZQM-Computing/cog-cookbook) — Cloud Optimized GeoTIFF creation, validation, TiTiler serving
- [geopandas-cookbook](https://github.com/ZQM-Computing/geopandas-cookbook) — GeoDataFrame patterns: joins, overlays, and spatial analysis

Related cookbook links are documentation references unless a specific pattern documents and validates a build dependency, runtime dependency, data flow, or deployment relationship.

## Maintenance

Maintained independently by ZQM Computing. Fleet and version statements are dated observations; verify current versions and runtime state before adopting a pattern.

## Contributing

A contributing guide lands with the first pattern pass. Report security issues to <zqmcomputing@gmail.com> — please do not open a public issue for those.

## License

MIT — see [LICENSE](LICENSE).
