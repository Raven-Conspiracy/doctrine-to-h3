"""Input checks for H3 v4 indexing of synthetic doctrine geometry."""

from __future__ import annotations

from collections.abc import Sequence

from doctrine_h3.errors import DoctrineH3Error
from doctrine_h3.models import ControlMeasureKind, GeoPoint

MIN_RESOLUTION = 0
MAX_RESOLUTION = 15


def require_latitude(latitude: float) -> float:
    if not isinstance(latitude, int | float) or isinstance(latitude, bool):
        raise DoctrineH3Error("latitude must be a number")
    value = float(latitude)
    if value < -90.0 or value > 90.0:
        raise DoctrineH3Error("latitude must be between -90 and 90")
    return value


def require_longitude(longitude: float) -> float:
    if not isinstance(longitude, int | float) or isinstance(longitude, bool):
        raise DoctrineH3Error("longitude must be a number")
    value = float(longitude)
    if value < -180.0 or value > 180.0:
        raise DoctrineH3Error("longitude must be between -180 and 180")
    return value


def require_resolution(resolution: int) -> int:
    if not isinstance(resolution, int) or isinstance(resolution, bool):
        raise DoctrineH3Error("resolution must be an integer")
    if resolution < MIN_RESOLUTION or resolution > MAX_RESOLUTION:
        raise DoctrineH3Error("resolution must be between 0 and 15")
    return resolution


def require_kind(kind: str) -> ControlMeasureKind:
    match kind:
        case "assembly_area" | "checkpoint" | "phase_line":
            return kind
        case _:
            raise DoctrineH3Error(
                "kind must be one of: assembly_area, checkpoint, phase_line"
            )


def require_point(point: GeoPoint) -> GeoPoint:
    return GeoPoint(
        latitude=require_latitude(point.latitude),
        longitude=require_longitude(point.longitude),
    )


def require_vertices(
    vertices: Sequence[GeoPoint], *, minimum: int
) -> tuple[GeoPoint, ...]:
    cleaned = tuple(require_point(vertex) for vertex in vertices)
    if len(cleaned) < minimum:
        raise DoctrineH3Error(f"at least {minimum} vertices are required")
    return cleaned
