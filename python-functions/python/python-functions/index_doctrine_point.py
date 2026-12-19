"""Foundry wrapper: index a synthetic doctrine point to an H3 v4 cell."""

from __future__ import annotations

from doctrine_h3 import index_point
from foundry_runtime import Double, Integer, function


@function
def index_doctrine_point(
    latitude: Double, longitude: Double, resolution: Integer
) -> str:
    """Return the H3 v4 cell for a WGS84 point.

    Example (synthetic North Atlantic tabletop point):
    latitude=45.02, longitude=-29.97, resolution=7
    """
    return index_point(latitude, longitude, resolution).cell
