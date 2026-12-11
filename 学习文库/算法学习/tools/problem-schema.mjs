import { readFile } from "node:fs/promises";

export const PROBLEM_SCHEMA_VERSION = 5;

export function assertProblemBank(manifest, label = "problems.json") {
  if (manifest?.schemaVersion !== PROBLEM_SCHEMA_VERSION) {
    throw new Error(
      `${label}: expected schemaVersion ${PROBLEM_SCHEMA_VERSION}, found ${manifest?.schemaVersion}`,
    );
  }
  if (!Array.isArray(manifest.problems)) {
    throw new Error(`${label}: problems must be an array`);
  }
  for (const [index, record] of manifest.problems.entries()) {
    if (!record || typeof record !== "object") {
      throw new Error(`${label}: problems[${index}] must be an object`);
    }
    if (!record.officialProblem || typeof record.officialProblem !== "object") {
      throw new Error(`${label}: problems[${index}] is missing officialProblem`);
    }
    if (!record.localCuration || typeof record.localCuration !== "object") {
      throw new Error(`${label}: problems[${index}] is missing localCuration`);
    }
    const unknown = Object.keys(record).filter(
      (key) => key !== "officialProblem" && key !== "localCuration",
    );
    if (unknown.length) {
      throw new Error(
        `${label}: problems[${index}] has unknown fields: ${unknown.join(", ")}`,
      );
    }
  }
  return manifest;
}

export function flattenProblemRecord(record) {
  return {
    ...record.officialProblem,
    ...record.localCuration,
    curation: {
      hot100: record.localCuration.hot100,
      localSolution: record.localCuration.localSolution,
      systemForms: record.localCuration.systemForms,
    },
  };
}

export function flattenProblemBank(manifest, label = "problems.json") {
  assertProblemBank(manifest, label);
  return {
    ...manifest,
    problems: manifest.problems.map(flattenProblemRecord),
  };
}

export async function loadProblemBank(path, label = "problems.json") {
  return flattenProblemBank(JSON.parse(await readFile(path, "utf8")), label);
}
