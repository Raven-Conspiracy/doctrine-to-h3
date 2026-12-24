import { describe, expect, it } from "vitest";

import { DoctrineH3Error } from "../domain/errors";
import indexDoctrinePoint from "./indexDoctrinePoint";
import { loadLanternRidgeFixture } from "./loadFixture";

describe("indexDoctrinePoint", () => {
  it("indexes the synthetic assembly-area centroid to the expected H3 v4 cell", () => {
    const fixture = loadLanternRidgeFixture();
    const assembly = fixture.measures.find(
      (measure) => measure.measureId === "CM-SYN-AA-01",
    );
    expect(assembly).toBeDefined();
    if (assembly === undefined) {
      return;
    }

    const cell = indexDoctrinePoint(
      assembly.centroid.latitude,
      assembly.centroid.longitude,
      assembly.resolution,
    );
    expect(cell).toBe("871a4d0ecffffff");
  });

  it("rejects a latitude outside WGS84 bounds", () => {
    expect(() => indexDoctrinePoint(91, -29.97, 7)).toThrow(DoctrineH3Error);
  });
});
