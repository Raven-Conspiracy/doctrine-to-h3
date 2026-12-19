import { describe, expect, it } from "vitest";

import { DoctrineH3Error } from "../domain/errors";
import coverDoctrineArea from "./coverDoctrineArea";
import { loadLanternRidgeFixture } from "./loadFixture";

describe("coverDoctrineArea", () => {
  it("covers the synthetic assembly area with a stable H3 v4 cell set", () => {
    const fixture = loadLanternRidgeFixture();
    const assembly = fixture.measures.find(
      (measure) => measure.measureId === "CM-SYN-AA-01",
    );
    expect(assembly).toBeDefined();
    if (assembly === undefined) {
      return;
    }

    const cells = coverDoctrineArea(
      assembly.vertices.map((vertex) => vertex.latitude),
      assembly.vertices.map((vertex) => vertex.longitude),
      assembly.resolution,
    );
    expect(cells).toEqual([
      "871a4d0e8ffffff",
      "871a4d0ecffffff",
      "871a4d0edffffff",
    ]);
  });

  it("rejects mismatched latitude and longitude lists", () => {
    expect(() => coverDoctrineArea([45.0, 45.0, 45.05], [-30.0, -29.95], 7)).toThrow(
      DoctrineH3Error,
    );
  });
});
