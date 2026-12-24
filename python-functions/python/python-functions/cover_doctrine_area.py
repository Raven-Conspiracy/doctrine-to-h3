"""Foundry wrapper: cover a synthetic doctrine polygon with H3 v4 cells."""

from __future__ import annotations

from doctrine_h3 import GeoPoint, cover_area
from doctrine_h3.errors import DoctrineH3Error
from foundry_runtime import Double, Integer, function


@function
def cover_doctrine_area(
    latitudes: list[Double],
    longitudes: list[Double],
    resolution: Integer,
) -> list[str]:
    """Return sorted H3 v4 cells covering a polygon.

    `latitudes` and `longitudes` must be the same length and describe a ring of
    at least three WGS84 vertices. Example: the synthetic assembly area in
    `synthetic-data/exercise-lantern-ridge.json`.
    """
    if len(latitudes) != len(longitudes):
        raise DoctrineH3Error("latitudes and longitudes must be the same length")
    vertices = [
        GeoPoint(latitude=latitude, longitude=longitude)
        for latitude, longitude in zip(latitudes, longitudes, strict=True)
    ]
    return list(cover_area(vertices, resolution))
