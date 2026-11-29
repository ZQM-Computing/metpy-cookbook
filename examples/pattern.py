#!/usr/bin/env python3
"""Compute dew point from temperature and relative humidity using the Magnus formula.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"temperature_c":20.0,"relative_humidity":50.0}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    temperature = float(data["temperature_c"])
    humidity = float(data["relative_humidity"]) / 100.0
    gamma = math.log(humidity) + (17.625 * temperature) / (243.04 + temperature)
    dewpoint = (243.04 * gamma) / (17.625 - gamma)
    return {"dewpoint_c": round(dewpoint, 2)}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
