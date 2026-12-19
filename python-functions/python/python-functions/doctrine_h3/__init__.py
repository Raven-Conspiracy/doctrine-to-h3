"""Pure, Foundry-token-free doctrine-to-H3 domain logic (H3 v4)."""

from doctrine_h3.errors import DoctrineH3Error
from doctrine_h3.fixture import load_fixture, parse_fixture
from doctrine_h3.index import cover_area, index_control_measure, index_point
from doctrine_h3.models import (
    ControlMeasure,
    GeoPoint,
    IndexedControlMeasure,
    IndexedPoint,
)

__all__ = [
    "ControlMeasure",
    "DoctrineH3Error",
    "GeoPoint",
    "IndexedControlMeasure",
    "IndexedPoint",
    "cover_area",
    "index_control_measure",
    "index_point",
    "load_fixture",
    "parse_fixture",
]
