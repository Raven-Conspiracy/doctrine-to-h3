/** Typed models for unclassified synthetic doctrine control measures. */

export type ControlMeasureKind = "assembly_area" | "checkpoint" | "phase_line";

export const ALLOWED_KINDS: readonly ControlMeasureKind[] = [
  "assembly_area",
  "checkpoint",
  "phase_line",
];

export interface GeoPoint {
  latitude: number;
  longitude: number;
}

export interface ControlMeasure {
  measureId: string;
  kind: ControlMeasureKind;
  label: string;
  resolution: number;
  centroid: GeoPoint;
  vertices: readonly GeoPoint[];
}

export interface IndexedPoint {
  cell: string;
  resolution: number;
  latitude: number;
  longitude: number;
}

export interface IndexedControlMeasure {
  measureId: string;
  kind: ControlMeasureKind;
  label: string;
  resolution: number;
  centroidCell: string;
  cells: readonly string[];
}

export interface DoctrineFixture {
  classification: "UNCLASSIFIED";
  source: "synthetic";
  exerciseName: string;
  disclaimer: string;
  measures: readonly ControlMeasure[];
}
