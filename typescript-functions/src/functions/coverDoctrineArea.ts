import { coverArea } from "../domain/doctrineH3";
import { DoctrineH3Error } from "../domain/errors";
import type { GeoPoint } from "../domain/models";
import type { Double, Integer } from "../foundry/types";

/**
 * Cover a synthetic doctrine polygon with H3 v4 cells.
 *
 * `latitudes` and `longitudes` must be the same length and describe a ring of
 * at least three WGS84 vertices.
 */
export default function coverDoctrineArea(
  latitudes: Double[],
  longitudes: Double[],
  resolution: Integer,
): string[] {
  if (latitudes.length !== longitudes.length) {
    throw new DoctrineH3Error("latitudes and longitudes must be the same length");
  }
  const vertices: GeoPoint[] = latitudes.map((latitude, index) => {
    const longitude = longitudes[index];
    if (longitude === undefined) {
      throw new DoctrineH3Error("latitudes and longitudes must be the same length");
    }
    return { latitude, longitude };
  });
  return coverArea(vertices, resolution);
}
