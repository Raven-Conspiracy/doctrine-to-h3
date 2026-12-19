import { isValidCell, latLngToCell, polygonToCells } from "h3-js";

import { DoctrineH3Error } from "./errors";
import type {
  ControlMeasure,
  GeoPoint,
  IndexedControlMeasure,
  IndexedPoint,
} from "./models";
import {
  requireKind,
  requireLatitude,
  requireLongitude,
  requirePoint,
  requireResolution,
  requireVertices,
} from "./validate";

/** Index a WGS84 point to an H3 v4 cell. */
export function indexPoint(
  latitude: number,
  longitude: number,
  resolution: number,
): IndexedPoint {
  const lat = requireLatitude(latitude);
  const lng = requireLongitude(longitude);
  const res = requireResolution(resolution);
  const cell = latLngToCell(lat, lng, res);
  if (!isValidCell(cell)) {
    throw new DoctrineH3Error("H3 produced an invalid cell");
  }
  return { cell, resolution: res, latitude: lat, longitude: lng };
}

/** Cover a polygon of WGS84 vertices with H3 v4 cells. */
export function coverArea(
  vertices: readonly GeoPoint[],
  resolution: number,
): string[] {
  const res = requireResolution(resolution);
  const cleaned = requireVertices(vertices, 3);
  const ring = cleaned.map((vertex) => [vertex.latitude, vertex.longitude]);
  const cells = [...polygonToCells(ring, res)].sort();
  if (cells.length === 0) {
    throw new DoctrineH3Error("polygon covering produced no H3 cells");
  }
  return cells;
}

/** Index each phase-line vertex to an H3 v4 cell. */
export function indexPhaseLine(
  vertices: readonly GeoPoint[],
  resolution: number,
): string[] {
  const res = requireResolution(resolution);
  const cleaned = requireVertices(vertices, 2);
  const cells = new Set(
    cleaned.map((vertex) => indexPoint(vertex.latitude, vertex.longitude, res).cell),
  );
  return [...cells].sort();
}

/** Index a synthetic control measure using public doctrinal geometry types. */
export function indexControlMeasure(
  measure: ControlMeasure,
): IndexedControlMeasure {
  const kind = requireKind(measure.kind);
  const resolution = requireResolution(measure.resolution);
  const centroid = requirePoint(measure.centroid);
  const centroidCell = indexPoint(
    centroid.latitude,
    centroid.longitude,
    resolution,
  ).cell;

  let cells: string[];
  switch (kind) {
    case "checkpoint":
      cells = [centroidCell];
      break;
    case "phase_line":
      cells = indexPhaseLine(measure.vertices, resolution);
      break;
    case "assembly_area": {
      const covered = new Set(coverArea(measure.vertices, resolution));
      covered.add(centroidCell);
      cells = [...covered].sort();
      break;
    }
    default: {
      const exhaustive: never = kind;
      throw new DoctrineH3Error(`unsupported control measure kind: ${exhaustive}`);
    }
  }

  return {
    measureId: measure.measureId,
    kind,
    label: measure.label,
    resolution,
    centroidCell,
    cells,
  };
}
