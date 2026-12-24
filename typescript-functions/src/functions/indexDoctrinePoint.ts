import { indexPoint } from "../domain/doctrineH3";
import type { Double, Integer } from "../foundry/types";

/**
 * Index a synthetic doctrine point to an H3 v4 cell.
 *
 * File name matches the function name, and this function is the default export,
 * as required by Foundry TypeScript v2.
 *
 * Example (synthetic North Atlantic tabletop point):
 * latitude=45.02, longitude=-29.97, resolution=7
 */
export default function indexDoctrinePoint(
  latitude: Double,
  longitude: Double,
  resolution: Integer,
): string {
  return indexPoint(latitude, longitude, resolution).cell;
}
