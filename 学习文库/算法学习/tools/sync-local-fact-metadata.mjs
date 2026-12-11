import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

import {
  officialHints,
  splitOfficialContent,
} from "./upgrade-docs.mjs";
import {
  PROBLEM_SCHEMA_VERSION,
  flattenProblemBank,
} from "./problem-schema.mjs";

const scriptDirectory = path.dirname(fileURLToPath(import.meta.url));
const libraryRoot = path.resolve(scriptDirectory, "..");
const manifestPath = path.join(libraryRoot, "problems.json");

function jsonValue(value) {
  return JSON.stringify(value);
}

function replaceTopLevelField(lines, key, value) {
  const expression = new RegExp(`^${key}:`);
  const index = lines.findIndex((line) => expression.test(line));
  const replacement = `${key}: ${value}`;
  if (index >= 0) {
    lines[index] = replacement;
  } else {
    lines.push(replacement);
  }
}

function replaceSectionHashes(lines, hashes) {
  const start = lines.findIndex((line) => /^sourceSectionHashes:/.test(line));
  const block = [
    "sourceSectionHashes:",
    ...Object.entries(hashes).map(([key, value]) => `  ${key}: ${jsonValue(value)}`),
  ];
  if (start < 0) {
    lines.push(...block);
    return;
  }
  let end = start + 1;
  while (end < lines.length && /^\s{2}[A-Za-z]/.test(lines[end])) {
    end += 1;
  }
  lines.splice(start, end - start, ...block);
}

function updateFrontMatter(markdown, problem) {
  const match = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?/.exec(markdown);
  if (!match) {
    throw new Error(`${problem.id}: front matter is missing`);
  }
  const lines = match[1].split(/\r?\n/);
  const fields = [
    ["schemaVersion", "3"],
    ["type", jsonValue("problem")],
    ["leetcodeId", String(problem.id)],
    ["slug", jsonValue(problem.slug)],
    ["titleCn", jsonValue(problem.titleCn)],
    ["titleEn", jsonValue(problem.titleEn)],
    ["difficulty", jsonValue(problem.difficulty)],
    ["sourceUrl", jsonValue(problem.sourceUrl)],
    ["sourceCheckedAt", jsonValue(problem.sourceCheckedAt)],
    ["sourceContentSha256", jsonValue(problem.sourceContentSha256)],
    ["sourceFactsSha256", jsonValue(problem.sourceFactsSha256)],
    ["primaryPattern", jsonValue(problem.primaryPattern)],
  ];
  for (const [key, value] of fields) {
    replaceTopLevelField(lines, key, value);
  }
  replaceSectionHashes(lines, problem.sourceSectionHashes);
  return `---\n${lines.join("\n")}\n---\n${markdown.slice(match[0].length)}`;
}

function replaceSectionIfPresent(markdown, heading, body) {
  const escaped = heading.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const expression = new RegExp(
    `^## ${escaped}[ \\t]*$\\n?([\\s\\S]*?)(?=^##[ \\t]+|(?![\\s\\S]))`,
    "m",
  );
  if (!expression.test(markdown)) {
    return markdown;
  }
  return markdown.replace(
    expression,
    `## ${heading}\n\n${body.trim()}\n\n`,
  );
}

const manifest = flattenProblemBank(JSON.parse(await readFile(manifestPath, "utf8")));
if (manifest.schemaVersion !== PROBLEM_SCHEMA_VERSION || manifest.problems.length !== 111) {
  throw new Error(
    `Expected schema v${PROBLEM_SCHEMA_VERSION} with 111 problems, found v${manifest.schemaVersion} with ${manifest.problems?.length} problems`,
  );
}

let updated = 0;
for (const problem of manifest.problems) {
  if (!problem.relativePath) continue;
  const filePath = path.join(libraryRoot, ...problem.relativePath.split("/"));
  const original = await readFile(filePath, "utf8");
  const official = splitOfficialContent(problem.translatedContentHtml);
  let markdown = updateFrontMatter(original, problem);
  markdown = replaceSectionIfPresent(
    markdown,
    "官方题意（LeetCode 中文题面）",
    `> 以下题意由官方中文题面快照转换为 Markdown；来源、核验日期和内容哈希见上方元信息。\n\n${official.description}`,
  );
  markdown = replaceSectionIfPresent(markdown, "官方示例", official.examples);
  markdown = replaceSectionIfPresent(markdown, "官方约束", official.constraints);
  markdown = replaceSectionIfPresent(markdown, "官方额外提示", officialHints(problem));
  await writeFile(filePath, markdown, "utf8");
  updated += 1;
}

console.log(`Synced official fact metadata in ${updated} local problem documents.`);
