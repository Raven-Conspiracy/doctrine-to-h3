import { indexControlMeasure } from "../domain/doctrineH3";
import { DoctrineH3Error } from "../domain/errors";
import type { GeoPoint, IndexedControlMeasure } from "../domain/models";
import { requireKind } from "../domain/validate";
import type { Double, Integer } from "../foundry/types";

/**
 * Foundry custom return type for an indexed synthetic control measure.
 *
 * TODO(verify): Foundry TypeScript v2 publishes this interface as a custom type.
 */
export interface IndexedControlMeasureResult {
  measureId: string;
  kind: string;
  label: string;
  resolution: Integer;
  centroidCell: string;
  cells: string[];
}

function verticesFromLists(
  vertexLatitudes: Double[] | undefined,
  vertexLongitudes: Double[] | undefined,
): GeoPoint[] {
  const latitudes = vertexLatitudes ?? [];
  const longitudes = vertexLongitudes ?? [];
  if (latitudes.length !== longitudes.length) {
    throw new DoctrineH3Error(
      "vertexLatitudes and vertexLongitudes must be the same length",
    );
  }
  return latitudes.map((latitude, index) => {
    const longitude = longitudes[index];
    if (longitude === undefined) {
      throw new DoctrineH3Error(
        "vertexLatitudes and vertexLongitudes must be the same length",
      );
    }
    return { latitude, longitude };
  });
}

function toResult(indexed: IndexedControlMeasure): IndexedControlMeasureResult {
  return {
    measureId: indexed.measureId,
    kind: indexed.kind,
    label: indexed.label,
    resolution: indexed.resolution,
    centroidCell: indexed.centroidCell,
    cells: [...indexed.cells],
  };
}

/**
 * Index a synthetic control measure and return its H3 v4 coverage.
 *
 * Supported `kind` values: `assembly_area`, `checkpoint`, `phase_line`.
 */
export default function indexDoctrineControlMeasure(
  measureId: string,
  kind: string,
  label: string,
  latitude: Double,
  longitude: Double,
  resolution: Integer,
  vertexLatitudes?: Double[],
  vertexLongitudes?: Double[],
): IndexedControlMeasureResult {
  return toResult(
    indexControlMeasure({
      measureId,
      kind: requireKind(kind),
      label,
      resolution,
      centroid: { latitude, longitude },
      vertices: verticesFromLists(vertexLatitudes, vertexLongitudes),
    }),
  );
}
