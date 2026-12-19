"""Tests for thin Foundry wrappers using the synthetic fixture."""

from __future__ import annotations

from pathlib import Path

from cover_doctrine_area import cover_doctrine_area
from doctrine_h3 import load_fixture
from index_doctrine_control_measure import index_doctrine_control_measure
from index_doctrine_point import index_doctrine_point


def test_index_doctrine_point_wrapper_matches_fixture_centroid(
    fixture_path: Path,
) -> None:
    measures = {measure.measure_id: measure for measure in load_fixture(fixture_path)}
    assembly = measures["CM-SYN-AA-01"]
    cell = index_doctrine_point(
        assembly.centroid.latitude,
        assembly.centroid.longitude,
        assembly.resolution,
    )
    assert cell == "871a4d0ecffffff"


def test_cover_doctrine_area_wrapper_matches_fixture_polygon(
    fixture_path: Path,
) -> None:
    measures = {measure.measure_id: measure for measure in load_fixture(fixture_path)}
    assembly = measures["CM-SYN-AA-01"]
    cells = cover_doctrine_area(
        [vertex.latitude for vertex in assembly.vertices],
        [vertex.longitude for vertex in assembly.vertices],
        assembly.resolution,
    )
    assert cells == [
        "871a4d0e8ffffff",
        "871a4d0ecffffff",
        "871a4d0edffffff",
    ]


def test_index_doctrine_control_measure_wrapper_reads_fixture(
    fixture_path: Path,
) -> None:
    measures = {measure.measure_id: measure for measure in load_fixture(fixture_path)}
    checkpoint = measures["CM-SYN-CP-01"]
    result = index_doctrine_control_measure(
        measure_id=checkpoint.measure_id,
        kind=checkpoint.kind,
        label=checkpoint.label,
        latitude=checkpoint.centroid.latitude,
        longitude=checkpoint.centroid.longitude,
        resolution=checkpoint.resolution,
    )
    assert result.measure_id == "CM-SYN-CP-01"
    assert result.kind == "checkpoint"
    assert result.cells == [result.centroid_cell]
