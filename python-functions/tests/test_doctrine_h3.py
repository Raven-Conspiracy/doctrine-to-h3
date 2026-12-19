"""Tests for pure synthetic doctrine-to-H3 indexing."""

from __future__ import annotations

from pathlib import Path

import pytest

from doctrine_h3 import (
    DoctrineH3Error,
    GeoPoint,
    cover_area,
    index_control_measure,
    index_point,
    load_fixture,
)

ASSEMBLY_VERTICES = (
    GeoPoint(45.00, -30.00),
    GeoPoint(45.00, -29.95),
    GeoPoint(45.05, -29.95),
    GeoPoint(45.05, -30.00),
)


def test_index_point_uses_h3_v4_cell_for_synthetic_centroid() -> None:
    indexed = index_point(45.02, -29.97, 7)
    assert indexed.cell == "871a4d0ecffffff"
    assert indexed.resolution == 7
    assert indexed.cell.startswith("87")


def test_cover_area_returns_stable_synthetic_assembly_cells() -> None:
    cells = cover_area(ASSEMBLY_VERTICES, 7)
    assert cells == (
        "871a4d0e8ffffff",
        "871a4d0ecffffff",
        "871a4d0edffffff",
    )


def test_fixture_measures_index_to_expected_h3_cells(fixture_path: Path) -> None:
    measures = {measure.measure_id: measure for measure in load_fixture(fixture_path)}

    checkpoint = index_control_measure(measures["CM-SYN-CP-01"])
    assert checkpoint.kind == "checkpoint"
    assert checkpoint.centroid_cell == index_point(45.01, -29.99, 8).cell
    assert checkpoint.cells == (checkpoint.centroid_cell,)

    phase_line = index_control_measure(measures["CM-SYN-PL-01"])
    assert phase_line.kind == "phase_line"
    assert len(phase_line.cells) >= 2
    assert phase_line.centroid_cell in phase_line.cells

    assembly = index_control_measure(measures["CM-SYN-AA-01"])
    assert assembly.kind == "assembly_area"
    assert assembly.centroid_cell == "871a4d0ecffffff"
    assert set(cover_area(ASSEMBLY_VERTICES, 7)).issubset(assembly.cells)


@pytest.mark.parametrize(
    ("latitude", "longitude", "resolution", "match"),
    [
        (91.0, -29.97, 7, "latitude"),
        (45.02, -181.0, 7, "longitude"),
        (45.02, -29.97, 16, "resolution"),
    ],
)
def test_index_point_rejects_invalid_inputs(
    latitude: float, longitude: float, resolution: int, match: str
) -> None:
    with pytest.raises(DoctrineH3Error, match=match):
        index_point(latitude, longitude, resolution)


def test_cover_area_rejects_short_rings() -> None:
    with pytest.raises(DoctrineH3Error, match="at least 3 vertices"):
        cover_area((GeoPoint(45.00, -30.00), GeoPoint(45.00, -29.95)), 7)
