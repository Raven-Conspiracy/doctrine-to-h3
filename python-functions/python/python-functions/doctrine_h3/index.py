"""H3 v4 indexing for synthetic doctrine points, areas, and control measures."""

from __future__ import annotations

from collections.abc import Sequence

import h3

from doctrine_h3.errors import DoctrineH3Error
from doctrine_h3.models import (
    ControlMeasure,
    GeoPoint,
    IndexedControlMeasure,
    IndexedPoint,
)
from doctrine_h3.validate import (
    require_kind,
    require_latitude,
    require_longitude,
    require_point,
    require_resolution,
    require_vertices,
)


def index_point(latitude: float, longitude: float, resolution: int) -> IndexedPoint:
    """Index a WGS84 point to an H3 v4 cell."""
    lat = require_latitude(latitude)
    lng = require_longitude(longitude)
    res = require_resolution(resolution)
    cell = h3.latlng_to_cell(lat, lng, res)
    if not h3.is_valid_cell(cell):
        raise DoctrineH3Error("H3 produced an invalid cell")
    return IndexedPoint(cell=cell, resolution=res, latitude=lat, longitude=lng)


def cover_area(vertices: Sequence[GeoPoint], resolution: int) -> tuple[str, ...]:
    """Cover a polygon of WGS84 vertices with H3 v4 cells."""
    res = require_resolution(resolution)
    cleaned = require_vertices(vertices, minimum=3)
    ring = [(vertex.latitude, vertex.longitude) for vertex in cleaned]
    polygon = h3.LatLngPoly(ring)
    cells = tuple(sorted(h3.polygon_to_cells(polygon, res)))
    if not cells:
        raise DoctrineH3Error("polygon covering produced no H3 cells")
    return cells


def index_phase_line(vertices: Sequence[GeoPoint], resolution: int) -> tuple[str, ...]:
    """Index each phase-line vertex to an H3 v4 cell."""
    res = require_resolution(resolution)
    cleaned = require_vertices(vertices, minimum=2)
    cells = {
        index_point(vertex.latitude, vertex.longitude, res).cell for vertex in cleaned
    }
    return tuple(sorted(cells))


def index_control_measure(measure: ControlMeasure) -> IndexedControlMeasure:
    """Index a synthetic control measure using public doctrinal geometry types."""
    kind = require_kind(measure.kind)
    resolution = require_resolution(measure.resolution)
    centroid = require_point(measure.centroid)
    centroid_cell = index_point(centroid.latitude, centroid.longitude, resolution).cell

    if kind == "checkpoint":
        cells = (centroid_cell,)
    elif kind == "phase_line":
        cells = index_phase_line(measure.vertices, resolution)
    elif kind == "assembly_area":
        covered = set(cover_area(measure.vertices, resolution))
        covered.add(centroid_cell)
        cells = tuple(sorted(covered))
    else:
        raise DoctrineH3Error(f"unsupported control measure kind: {kind}")

    return IndexedControlMeasure(
        measure_id=measure.measure_id,
        kind=kind,
        label=measure.label,
        resolution=resolution,
        centroid_cell=centroid_cell,
        cells=cells,
    )
