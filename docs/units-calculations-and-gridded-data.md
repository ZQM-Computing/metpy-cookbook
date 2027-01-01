# Units, calculations, and gridded data

MetPy is a Python library for meteorological calculations, built on NumPy,
xarray, and the Pint units library. Its central idea is that quantities carry
their units through a calculation, so a temperature in degrees Celsius
cannot silently be added to one in kelvin, and a wind speed in knots is
converted rather than assumed. This page describes using that model well and
handling gridded data without losing track of coordinates. It complements
the offline pattern in this repository, which computes dew point from
temperature and relative humidity with the Magnus formula using only the
Python standard library. That pattern does not import MetPy; the library,
its dependencies, and any dataset workflow are not validated by this
repository, so confirm behavior against the versions you install.

## Attach units at the boundary

The discipline that makes MetPy worthwhile is attaching units as soon as data
enters your code, and letting the library convert from there. Read a value,
know its unit from the data source's documentation, and construct a quantity
immediately. Calculations then check dimensional consistency: asking for a
dew point from a temperature and a relative humidity works, while passing a
pressure where a temperature belongs raises an error instead of producing a
plausible wrong number. When a result leaves your code for a file, a plot,
or another system, convert explicitly to the unit that consumer expects and
record that unit in the output. Stripping units early to get plain arrays,
then remembering units in variable names, recreates exactly the class of bug
the library exists to prevent.

Relative humidity illustrates the need for care: it may arrive as a fraction
between zero and one, or as a percent. Both are dimensionless, so unit
checking alone cannot distinguish them, and confusing them changes a dew
point dramatically. The same trap applies to mixing ratio in grams per
kilogram versus kilograms per kilogram, and to angles in degrees versus
radians. Validate ranges at the boundary: a relative humidity above one in
fraction form, or a dew point above the air temperature beyond rounding,
indicates an input problem that should stop the calculation, not flow into a
product.

## Choose calculations deliberately

MetPy provides thermodynamic, kinematic, and severe-weather calculations,
from dew point and equivalent potential temperature to wind components,
vorticity, and convective indices. Each function documents its formula,
assumptions, and expected inputs. Read that documentation for the function
you use, especially where several formulations exist. Saturation vapor
pressure, for instance, has multiple approximations with different valid
temperature ranges; the Magnus form used by the offline pattern here is a
reasonable approximation over ordinary surface temperatures, but a study
spanning extreme cold should choose a formulation rated for that range and
say which one was used. Record function names, library version, and any
non-default options alongside results, so a number can be reproduced and its
method stated.

Sanity-check outputs against physical expectations and, where possible,
against an independent calculation for a few cases. Dew point at saturation
equals air temperature. Wind components reconstruct the original speed and
direction. A parcel lifted adiabatically cools at roughly the dry adiabatic
rate until saturation. These checks catch swapped arguments and unit errors
that no type system can.

## Gridded data and coordinates

For gridded model or reanalysis data, MetPy works with xarray and understands
common coordinate conventions through its accessors, including map
projections from CF metadata. The practical risks are coordinate mistakes:
latitude stored north-to-south versus south-to-north, longitude in a
zero-to-360 range versus minus-180-to-180, pressure levels in pascals versus
hectopascals, and time coordinates with units and calendars that need
decoding. Inspect coordinates explicitly when a dataset is first opened:
print ranges, spacing, and units, and plot or sample a known location before
computing anything. A field that is flipped or shifted still produces smooth,
professional-looking output, which is why the check must be against geography
you recognize, such as a coastline or a station value.

Derivative calculations such as vorticity, divergence, and frontogenesis
depend on grid spacing in physical distance, which varies with latitude on a
regular latitude-longitude grid. Use the library's grid-spacing helpers with
the dataset's projection rather than assuming constant spacing, and be aware
that derivatives amplify noise: smoothing choices change the result and
should be documented. Vertical calculations need the same care with level
ordering and whether levels are pressure, height, or model sigma surfaces.

## Validation, provenance, and operations

Keep a small set of fixture cases with known answers, computed independently
or taken from published examples, and run them when the library version
changes. Meteorological formulas are stable, but function signatures,
defaults, and unit handling evolve, and a silent change in a default is
exactly what fixtures catch. Pin MetPy and its scientific dependencies for
reproducible work, since NumPy and xarray upgrades can change behavior
beneath unchanged code. Store input dataset identity, retrieval date, and
subset parameters with outputs; reanalysis and model archives are updated
and reissued, and a result that cannot name its input cannot be defended.
Handle missing data explicitly rather than letting masked or NaN values
propagate into means that quietly shrink their sample. Finally, state the
valid range and assumptions of every derived product you publish. A dew point,
heat index, or convective parameter presented without its formula, input
units, and data source asks the reader to trust arithmetic they cannot
inspect, and the whole point of a units-aware library is that such trust
should not be necessary.
