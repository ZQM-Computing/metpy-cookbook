# Installation

## Current offline pattern

The current dew-point example uses the Python standard library only. MetPy, NumPy, xarray, netCDF libraries, meteorological datasets, credentials, and network access are **not required** for this offline fixture.

Requirements:
- Python 3.11 or newer.
- Git, to clone the repository.
- No third-party Python packages.

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python examples/pattern.py
python -m unittest discover -s tests -v
```

Windows PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python examples/pattern.py
python -m unittest discover -s tests -v
```

Expected: JSON output containing a dew-point value in degrees Celsius. This offline pattern implements the Magnus approximation directly; it does not import or validate MetPy.

## Optional MetPy environment for future live patterns

When a cookbook pattern actually imports MetPy, create a separate environment and install MetPy from the Python package index:

```bash
python -m pip install metpy
python -c "import metpy; print(metpy.__version__)"
```

This optional command is not a pinned or tested runtime contract for the current repository. Before a MetPy-dependent example is added, declare supported versions and direct/transitive dependencies in a project manifest and validate on each claimed OS. Gridded datasets such as GFS subsets must have documented source, vintage, license, size, and retrieval steps.

Current repository status: **offline stdlib pattern; MetPy live-tool path not implemented or verified**.

## Cleanup

Deactivate with `deactivate`; remove only the local `.venv`. No external data or service is created by the offline example.
