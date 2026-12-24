import { DoctrineH3Error } from "./errors";
import {
  ALLOWED_KINDS,
  type ControlMeasureKind,
  type GeoPoint,
} from "./models";

const MIN_RESOLUTION = 0;
const MAX_RESOLUTION = 15;

export function requireLatitude(latitude: number): number {
  if (!Number.isFinite(latitude) || latitude < -90 || latitude > 90) {
    throw new DoctrineH3Error("latitude must be between -90 and 90");
  }
  return latitude;
}

export function requireLongitude(longitude: number): number {
  if (!Number.isFinite(longitude) || longitude < -180 || longitude > 180) {
    throw new DoctrineH3Error("longitude must be between -180 and 180");
  }
  return longitude;
}

export function requireResolution(resolution: number): number {
  if (!Number.isInteger(resolution) || resolution < MIN_RESOLUTION || resolution > MAX_RESOLUTION) {
    throw new DoctrineH3Error("resolution must be an integer between 0 and 15");
  }
  return resolution;
}

export function requireKind(kind: string): ControlMeasureKind {
  if ((ALLOWED_KINDS as readonly string[]).includes(kind)) {
    return kind as ControlMeasureKind;
  }
  throw new DoctrineH3Error(
    "kind must be one of: assembly_area, checkpoint, phase_line",
  );
}

export function requirePoint(point: GeoPoint): GeoPoint {
  return {
    latitude: requireLatitude(point.latitude),
    longitude: requireLongitude(point.longitude),
  };
}

export function requireVertices(
  vertices: readonly GeoPoint[],
  minimum: number,
): GeoPoint[] {
  const cleaned = vertices.map(requirePoint);
  if (cleaned.length < minimum) {
    throw new DoctrineH3Error(`at least ${minimum} vertices are required`);
  }
  return cleaned;
}
