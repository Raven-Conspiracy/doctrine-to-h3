"""Load unclassified synthetic doctrine-to-H3 fixtures."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from doctrine_h3.errors import DoctrineH3Error
from doctrine_h3.models import ControlMeasure, GeoPoint
from doctrine_h3.validate import require_kind, require_point, require_resolution


def _require_mapping(value: object, field_name: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise DoctrineH3Error(f"{field_name} must be an object")
    return value


def _parse_point(value: object, field_name: str) -> GeoPoint:
    payload = _require_mapping(value, field_name)
    try:
        latitude = payload["latitude"]
        longitude = payload["longitude"]
    except KeyError as exc:
        raise DoctrineH3Error(f"{field_name} is missing latitude or longitude") from exc
    return require_point(GeoPoint(latitude=float(latitude), longitude=float(longitude)))


def parse_fixture(payload: object) -> tuple[ControlMeasure, ...]:
    """Parse a synthetic fixture document into control measures."""
    document = _require_mapping(payload, "fixture")
    classification = document.get("classification")
    source = document.get("source")
    if classification != "UNCLASSIFIED":
        raise DoctrineH3Error("fixture classification must be UNCLASSIFIED")
    if source != "synthetic":
        raise DoctrineH3Error("fixture source must be synthetic")

    raw_measures = document.get("measures")
    if not isinstance(raw_measures, list) or not raw_measures:
        raise DoctrineH3Error("fixture must include at least one measure")

    measures: list[ControlMeasure] = []
    for index, raw_measure in enumerate(raw_measures):
        measure = _require_mapping(raw_measure, f"measures[{index}]")
        raw_vertices = measure.get("vertices", [])
        if not isinstance(raw_vertices, list):
            raise DoctrineH3Error(f"measures[{index}].vertices must be a list")
        vertices = tuple(
            _parse_point(vertex, f"measures[{index}].vertices[{vertex_index}]")
            for vertex_index, vertex in enumerate(raw_vertices)
        )
        measures.append(
            ControlMeasure(
                measure_id=str(measure.get("measureId", "")),
                kind=require_kind(str(measure.get("kind", ""))),
                label=str(measure.get("label", "")),
                resolution=require_resolution(int(measure.get("resolution", -1))),
                centroid=_parse_point(
                    measure.get("centroid"), f"measures[{index}].centroid"
                ),
                vertices=vertices,
            )
        )
        if not measures[-1].measure_id or not measures[-1].label:
            raise DoctrineH3Error(f"measures[{index}] needs measureId and label")
    return tuple(measures)


def load_fixture(path: Path) -> tuple[ControlMeasure, ...]:
    """Load and parse a synthetic fixture from disk."""
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise DoctrineH3Error(f"unable to read fixture: {path}") from exc
    except json.JSONDecodeError as exc:
        raise DoctrineH3Error(f"fixture is not valid JSON: {path}") from exc
    return parse_fixture(payload)
