"""Foundry wrapper: index a synthetic doctrine control measure onto H3."""

from __future__ import annotations

from dataclasses import dataclass

from doctrine_h3 import ControlMeasure, GeoPoint, index_control_measure
from doctrine_h3.errors import DoctrineH3Error
from doctrine_h3.validate import require_kind
from foundry_runtime import Double, Integer, function


@dataclass
class IndexedControlMeasureResult:
    """Foundry custom type for an indexed synthetic control measure.

    TODO(verify): Foundry publishes this dataclass as a custom return type.
    """

    measure_id: str
    kind: str
    label: str
    resolution: Integer
    centroid_cell: str
    cells: list[str]


def _vertices(
    vertex_latitudes: list[Double] | None,
    vertex_longitudes: list[Double] | None,
) -> tuple[GeoPoint, ...]:
    latitudes = vertex_latitudes or []
    longitudes = vertex_longitudes or []
    if len(latitudes) != len(longitudes):
        raise DoctrineH3Error(
            "vertex_latitudes and vertex_longitudes must be the same length"
        )
    return tuple(
        GeoPoint(latitude=latitude, longitude=longitude)
        for latitude, longitude in zip(latitudes, longitudes, strict=True)
    )


@function
def index_doctrine_control_measure(
    measure_id: str,
    kind: str,
    label: str,
    latitude: Double,
    longitude: Double,
    resolution: Integer,
    vertex_latitudes: list[Double] | None = None,
    vertex_longitudes: list[Double] | None = None,
) -> IndexedControlMeasureResult:
    """Index a synthetic control measure and return its H3 v4 coverage.

    Supported `kind` values: `assembly_area`, `checkpoint`, `phase_line`.
    Checkpoints ignore vertices. Phase lines need at least two vertices.
    Assembly areas need at least three vertices.
    """
    indexed = index_control_measure(
        ControlMeasure(
            measure_id=measure_id,
            kind=require_kind(kind),
            label=label,
            resolution=resolution,
            centroid=GeoPoint(latitude=latitude, longitude=longitude),
            vertices=_vertices(vertex_latitudes, vertex_longitudes),
        )
    )
    return IndexedControlMeasureResult(
        measure_id=indexed.measure_id,
        kind=indexed.kind,
        label=indexed.label,
        resolution=indexed.resolution,
        centroid_cell=indexed.centroid_cell,
        cells=list(indexed.cells),
    )
