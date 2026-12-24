import { describe, expect, it } from "vitest";

import indexDoctrineControlMeasure from "./indexDoctrineControlMeasure";
import { loadLanternRidgeFixture } from "./loadFixture";

describe("indexDoctrineControlMeasure", () => {
  it("indexes the synthetic checkpoint from EXERCISE LANTERN RIDGE", () => {
    const fixture = loadLanternRidgeFixture();
    const checkpoint = fixture.measures.find(
      (measure) => measure.measureId === "CM-SYN-CP-01",
    );
    expect(checkpoint).toBeDefined();
    if (checkpoint === undefined) {
      return;
    }

    const result = indexDoctrineControlMeasure(
      checkpoint.measureId,
      checkpoint.kind,
      checkpoint.label,
      checkpoint.centroid.latitude,
      checkpoint.centroid.longitude,
      checkpoint.resolution,
    );
    expect(result.measureId).toBe("CM-SYN-CP-01");
    expect(result.kind).toBe("checkpoint");
    expect(result.cells).toEqual([result.centroidCell]);
  });

  it("indexes the synthetic phase line and assembly area from the fixture", () => {
    const fixture = loadLanternRidgeFixture();
    const phaseLine = fixture.measures.find(
      (measure) => measure.measureId === "CM-SYN-PL-01",
    );
    const assembly = fixture.measures.find(
      (measure) => measure.measureId === "CM-SYN-AA-01",
    );
    expect(phaseLine).toBeDefined();
    expect(assembly).toBeDefined();
    if (phaseLine === undefined || assembly === undefined) {
      return;
    }

    const indexedPhaseLine = indexDoctrineControlMeasure(
      phaseLine.measureId,
      phaseLine.kind,
      phaseLine.label,
      phaseLine.centroid.latitude,
      phaseLine.centroid.longitude,
      phaseLine.resolution,
      phaseLine.vertices.map((vertex) => vertex.latitude),
      phaseLine.vertices.map((vertex) => vertex.longitude),
    );
    expect(indexedPhaseLine.kind).toBe("phase_line");
    expect(indexedPhaseLine.cells.length).toBeGreaterThanOrEqual(2);
    expect(indexedPhaseLine.cells).toContain(indexedPhaseLine.centroidCell);

    const indexedAssembly = indexDoctrineControlMeasure(
      assembly.measureId,
      assembly.kind,
      assembly.label,
      assembly.centroid.latitude,
      assembly.centroid.longitude,
      assembly.resolution,
      assembly.vertices.map((vertex) => vertex.latitude),
      assembly.vertices.map((vertex) => vertex.longitude),
    );
    expect(indexedAssembly.centroidCell).toBe("871a4d0ecffffff");
    expect(indexedAssembly.cells).toEqual(
      expect.arrayContaining([
        "871a4d0e8ffffff",
        "871a4d0ecffffff",
        "871a4d0edffffff",
      ]),
    );
  });
});
