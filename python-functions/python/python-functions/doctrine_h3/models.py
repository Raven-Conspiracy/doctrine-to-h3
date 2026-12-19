"""Typed models for unclassified synthetic doctrine control measures."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

ControlMeasureKind = Literal["assembly_area", "checkpoint", "phase_line"]

ALLOWED_KINDS: frozenset[str] = frozenset({"assembly_area", "checkpoint", "phase_line"})


@dataclass(frozen=True)
class GeoPoint:
    """WGS84 latitude and longitude in decimal degrees."""

    latitude: float
    longitude: float


@dataclass(frozen=True)
class ControlMeasure:
    """Synthetic doctrine control measure used by tabletop indexing."""

    measure_id: str
    kind: ControlMeasureKind
    label: str
    resolution: int
    centroid: GeoPoint
    vertices: tuple[GeoPoint, ...]


@dataclass(frozen=True)
class IndexedPoint:
    """A WGS84 point indexed to an H3 v4 cell."""

    cell: str
    resolution: int
    latitude: float
    longitude: float


@dataclass(frozen=True)
class IndexedControlMeasure:
    """H3 coverage for one synthetic control measure."""

    measure_id: str
    kind: ControlMeasureKind
    label: str
    resolution: int
    centroid_cell: str
    cells: tuple[str, ...]
