import { DoctrineH3Error } from "./errors";
import type {
  ControlMeasure,
  DoctrineFixture,
  GeoPoint,
} from "./models";
import { requireKind, requirePoint, requireResolution } from "./validate";

function requireObject(value: unknown, fieldName: string): Record<string, unknown> {
  if (typeof value !== "object" || value === null || Array.isArray(value)) {
    throw new DoctrineH3Error(`${fieldName} must be an object`);
  }
  return value as Record<string, unknown>;
}

function parsePoint(value: unknown, fieldName: string): GeoPoint {
  const payload = requireObject(value, fieldName);
  if (typeof payload.latitude !== "number" || typeof payload.longitude !== "number") {
    throw new DoctrineH3Error(`${fieldName} is missing latitude or longitude`);
  }
  return requirePoint({
    latitude: payload.latitude,
    longitude: payload.longitude,
  });
}

/** Parse a synthetic fixture document into control measures. */
export function parseFixture(payload: unknown): DoctrineFixture {
  const document = requireObject(payload, "fixture");
  if (document.classification !== "UNCLASSIFIED") {
    throw new DoctrineH3Error("fixture classification must be UNCLASSIFIED");
  }
  if (document.source !== "synthetic") {
    throw new DoctrineH3Error("fixture source must be synthetic");
  }
  if (typeof document.exerciseName !== "string" || typeof document.disclaimer !== "string") {
    throw new DoctrineH3Error("fixture needs exerciseName and disclaimer");
  }
  if (!Array.isArray(document.measures) || document.measures.length === 0) {
    throw new DoctrineH3Error("fixture must include at least one measure");
  }

  const measures: ControlMeasure[] = document.measures.map((rawMeasure, index) => {
    const measure = requireObject(rawMeasure, `measures[${index}]`);
    if (typeof measure.measureId !== "string" || measure.measureId.length === 0) {
      throw new DoctrineH3Error(`measures[${index}] needs measureId`);
    }
    if (typeof measure.label !== "string" || measure.label.length === 0) {
      throw new DoctrineH3Error(`measures[${index}] needs label`);
    }
    if (typeof measure.kind !== "string") {
      throw new DoctrineH3Error(`measures[${index}] needs kind`);
    }
    if (typeof measure.resolution !== "number") {
      throw new DoctrineH3Error(`measures[${index}] needs resolution`);
    }
    const rawVertices = measure.vertices ?? [];
    if (!Array.isArray(rawVertices)) {
      throw new DoctrineH3Error(`measures[${index}].vertices must be a list`);
    }
    return {
      measureId: measure.measureId,
      kind: requireKind(measure.kind),
      label: measure.label,
      resolution: requireResolution(measure.resolution),
      centroid: parsePoint(measure.centroid, `measures[${index}].centroid`),
      vertices: rawVertices.map((vertex, vertexIndex) =>
        parsePoint(vertex, `measures[${index}].vertices[${vertexIndex}]`),
      ),
    };
  });

  return {
    classification: "UNCLASSIFIED",
    source: "synthetic",
    exerciseName: document.exerciseName,
    disclaimer: document.disclaimer,
    measures,
  };
}
