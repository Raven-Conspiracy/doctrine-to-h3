import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

import { parseFixture } from "../domain/fixture";
import type { DoctrineFixture } from "../domain/models";

const FIXTURE_PATH = resolve(
  dirname(fileURLToPath(import.meta.url)),
  "../../../synthetic-data/exercise-lantern-ridge.json",
);

/** Load the unclassified synthetic EXERCISE LANTERN RIDGE fixture. */
export function loadLanternRidgeFixture(): DoctrineFixture {
  const payload: unknown = JSON.parse(readFileSync(FIXTURE_PATH, "utf8"));
  return parseFixture(payload);
}
