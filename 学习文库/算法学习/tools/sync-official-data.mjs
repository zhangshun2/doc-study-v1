import { createHash } from "node:crypto";
import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

import { PROBLEM_SCHEMA_VERSION } from "./problem-schema.mjs";

const scriptDirectory = path.dirname(fileURLToPath(import.meta.url));
const libraryRoot = path.resolve(scriptDirectory, "..");
const curationPath = path.join(libraryRoot, "problem-curation.json");
const defaultOutputPath = path.join(libraryRoot, "problems.json");
const endpoint = "https://leetcode.cn/graphql/";

const query = `
query questionData($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    questionFrontendId
    title
    titleSlug
    translatedTitle
    translatedContent
    content
    difficulty
    topicTags { name translatedName slug }
    codeSnippets { lang langSlug code }
    hints
    exampleTestcases
    metaData
  }
}`;

const namedEntities = new Map([
  ["nbsp", " "],
  ["amp", "&"],
  ["lt", "<"],
  ["gt", ">"],
  ["quot", "\""],
  ["apos", "'"],
  ["#39", "'"],
  ["hellip", "..."],
]);

function fail(message) {
  throw new Error(message);
}

function decodeEntities(value) {
  return value
    .replace(/&#x([0-9a-f]+);/gi, (_, hex) => String.fromCodePoint(Number.parseInt(hex, 16)))
    .replace(/&#(\d+);/g, (_, decimal) => String.fromCodePoint(Number(decimal)))
    .replace(/&([a-z]+|#39);/gi, (match, name) => namedEntities.get(name.toLowerCase()) ?? match);
}

function htmlToPlainText(html) {
  return decodeEntities(
    html
      .replace(/<br\s*\/?\s*>/gi, "\n")
      .replace(/<sup[^>]*>([\s\S]*?)<\/sup>/gi, "^$1")
      .replace(/<sub[^>]*>([\s\S]*?)<\/sub>/gi, "_$1")
      .replace(/<\/(?:p|div|li|pre|ul|ol|h[1-6])>/gi, "\n")
      // LeetCode occasionally leaves comparison operators unescaped inside
      // <code>; only treat valid tag openings as markup so "1 <= n" survives.
      .replace(/<\/?[A-Za-z][^>]*>/g, ""),
  )
    .replace(/\u00a0/g, " ")
    .replace(/[ \t]+\n/g, "\n")
    .replace(/\n{3,}/g, "\n\n")
    .trim();
}

function uniqueStrings(values) {
  const result = [];
  const seen = new Set();
  for (const value of values) {
    const text = String(value ?? "").replace(/\s+/g, " ").trim();
    if (!text || seen.has(text)) continue;
    seen.add(text);
    result.push(text);
  }
  return result;
}

function headingMatch(content, label) {
  return new RegExp(
    `(?:<(?:p|div)[^>]*>\\s*)?<(?:b|strong)[^>]*>\\s*${label}\\s*[：:]?\\s*</(?:b|strong)>\\s*(?:</(?:p|div)>)?`,
    "i",
  ).exec(content);
}

function splitOfficialContent(content) {
  const example = /<(?:p|div)[^>]*>\s*<strong[^>]*>\s*示例/i.exec(content);
  const constraints = headingMatch(content, "提示");
  const advanced = headingMatch(content, "进阶");
  const descriptionEnd = Math.min(
    ...[example, constraints]
      .filter(Boolean)
      .map((match) => match.index),
    content.length,
  );
  const constraintsStart = constraints
    ? constraints.index + constraints[0].length
    : descriptionEnd;
  const constraintsEnd = advanced?.index ?? content.length;
  const advancedStart = advanced
    ? advanced.index + advanced[0].length
    : content.length;

  return {
    descriptionHtml: content.slice(0, descriptionEnd).trim(),
    constraintsHtml: constraints
      ? content.slice(constraintsStart, constraintsEnd).trim()
      : "",
    advancedHtml: advanced ? content.slice(advancedStart).trim() : "",
  };
}

function extractListItems(fragment) {
  const items = [...fragment.matchAll(/<li\b[^>]*>([\s\S]*?)<\/li>/gi)]
    .map((match) => htmlToPlainText(match[1]));
  if (items.length) {
    return uniqueStrings(items);
  }
  return htmlToPlainText(fragment)
    .split(/\n+/)
    .map((line) => line.replace(/^[-*]\s*/, "").trim())
    .filter(Boolean);
}

function extractOfficialExamples(html) {
  const fragments = [
    ...[...html.matchAll(/<pre\b[^>]*>([\s\S]*?)<\/pre>/gi)].map((match) => match[1]),
    ...[...html.matchAll(/<div\b[^>]*class=["'][^"']*example-block[^"']*["'][^>]*>([\s\S]*?)<\/div>/gi)]
      .map((match) => match[1]),
  ];
  const examples = [];
  const seen = new Set();
  for (const fragment of fragments) {
    const text = htmlToPlainText(fragment);
    const parts = text.match(/输入[：:]?\s*([\s\S]*?)\n输出[：:]?\s*([\s\S]*?)(?:\n解释[：:]?\s*([\s\S]*))?$/);
    if (!parts) continue;
    const example = {
      input: parts[1].trim(),
      output: parts[2].trim(),
      explanation: parts[3]?.trim() || null,
    };
    const key = `${example.input}\u0000${example.output}`;
    if (seen.has(key)) continue;
    seen.add(key);
    examples.push(example);
  }
  return examples;
}

function complexityStatements(fragment) {
  const text = htmlToPlainText(fragment);
  return uniqueStrings(
    text
      .split(/[。；\n]+/)
      .map((sentence) => sentence.trim())
      .filter((sentence) =>
        sentence.includes("复杂度") || /\bO\s*\(/.test(sentence),
      ),
  );
}

function sectionHash(value) {
  return createHash("sha256").update(value ?? "", "utf8").digest("hex");
}

function checkedDate() {
  return new Intl.DateTimeFormat("en-CA", {
    timeZone: "Asia/Shanghai",
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
  }).format(new Date());
}

async function fetchQuestion(problem, attempt = 1) {
  try {
    const response = await fetch(endpoint, {
      method: "POST",
      headers: {
        "accept": "application/json",
        "content-type": "application/json",
        "origin": "https://leetcode.cn",
        "referer": problem.sourceUrl,
        "user-agent": "Codex algorithm-library-sync/2.0",
      },
      body: JSON.stringify({
        operationName: "questionData",
        variables: { titleSlug: problem.slug },
        query,
      }),
      signal: AbortSignal.timeout(30000),
    });
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }
    const payload = await response.json();
    if (payload.errors?.length || !payload.data?.question) {
      throw new Error(JSON.stringify(payload.errors ?? "question missing"));
    }
    const question = payload.data.question;
    if (Number(question.questionFrontendId) !== Number(problem.id)) {
      throw new Error(
        `Expected id ${problem.id}, received ${question.questionFrontendId}`,
      );
    }
    if (question.titleSlug !== problem.slug) {
      throw new Error(
        `Expected slug ${problem.slug}, received ${question.titleSlug}`,
      );
    }
    return question;
  } catch (error) {
    if (attempt >= 5) {
      throw new Error(`${problem.id}-${problem.slug}: ${error.message}`);
    }
    await new Promise((resolve) => setTimeout(resolve, 700 * 2 ** (attempt - 1)));
    return fetchQuestion(problem, attempt + 1);
  }
}

async function mapWithConcurrency(items, concurrency, mapper) {
  const output = new Array(items.length);
  let nextIndex = 0;
  let completed = 0;
  async function worker() {
    while (true) {
      const index = nextIndex++;
      if (index >= items.length) return;
      output[index] = await mapper(items[index], index);
      completed += 1;
      if (completed % 20 === 0 || completed === items.length) {
        console.log(`Fetched ${completed}/${items.length} official records`);
      }
    }
  }
  await Promise.all(Array.from({ length: concurrency }, worker));
  return output;
}

function parseArguments() {
  let requestedIds = null;
  let outputPath = defaultOutputPath;
  for (const argument of process.argv.slice(2)) {
    if (argument.startsWith("--ids=")) {
      requestedIds = new Set(
        argument
          .slice("--ids=".length)
          .split(",")
          .map((value) => Number(value.trim()))
          .filter(Number.isInteger),
      );
    } else if (argument.startsWith("--output=")) {
      outputPath = path.resolve(argument.slice("--output=".length));
    } else {
      fail(`Unknown argument: ${argument}`);
    }
  }
  return { requestedIds, outputPath };
}

function normalizeSignature(raw) {
  if (!raw) return {};
  try {
    return JSON.parse(raw);
  } catch {
    return raw;
  }
}

function buildOfficialRecord(problem, question, date) {
  const content = question.translatedContent || question.content || "";
  const sections = splitOfficialContent(content);
  const constraints = extractListItems(sections.constraintsHtml);
  const descriptionComplexity = complexityStatements(sections.descriptionHtml);
  const constraintComplexity = complexityStatements(sections.constraintsHtml);
  const advancedComplexity = complexityStatements(sections.advancedHtml);
  const requiredComplexity = uniqueStrings([
    ...descriptionComplexity,
    ...constraintComplexity,
  ]);
  const complexityStatus = requiredComplexity.length
    ? "required"
    : advancedComplexity.length
      ? "advanced-only"
      : "not-specified";
  const signature = normalizeSignature(question.metaData);
  const javaTemplate = (question.codeSnippets ?? [])
    .find((snippet) => snippet.langSlug === "java")?.code ?? "";
  const facts = {
    officialTags: question.topicTags ?? [],
    officialExamples: extractOfficialExamples(content),
    signature,
    javaTemplate,
    officialHints: question.hints ?? [],
    exampleTestcases: question.exampleTestcases ?? "",
  };
  const sourceUrl = `https://leetcode.cn/problems/${question.titleSlug}/`;

  return {
    id: Number(problem.id),
    slug: question.titleSlug,
    titleCn: question.translatedTitle || problem.titleCn,
    titleEn: question.title,
    difficulty: question.difficulty,
    sourceUrl,
    sourceCheckedAt: date,
    relativePath: problem.localSolution?.relativePath ?? null,
    primaryPattern: problem.localSolution?.primaryPattern ?? null,
    ...facts,
    translatedContentHtml: content,
    descriptionHtml: sections.descriptionHtml,
    constraintsHtml: sections.constraintsHtml,
    advancedHtml: sections.advancedHtml,
    constraints,
    complexity: {
      status: complexityStatus,
      required: requiredComplexity,
      advanced: advancedComplexity,
      evidence: [
        ...descriptionComplexity.map((text) => ({ section: "description", text })),
        ...constraintComplexity.map((text) => ({ section: "constraints", text })),
        ...advancedComplexity.map((text) => ({ section: "advanced", text })),
      ],
      note: "只投影 LeetCode 原文中的复杂度语句；没有原文要求时明确标记未规定。",
    },
    sourceContentSha256: sectionHash(content),
    sourceFactsSha256: sectionHash(JSON.stringify(facts)),
    sourceSectionHashes: {
      description: sectionHash(sections.descriptionHtml),
      examples: sectionHash(JSON.stringify(facts.officialExamples)),
      constraints: sectionHash(sections.constraintsHtml),
      advanced: sectionHash(sections.advancedHtml),
      hints: sectionHash(JSON.stringify(facts.officialHints)),
      tags: sectionHash(JSON.stringify(facts.officialTags)),
      signature: sectionHash(JSON.stringify(facts.signature)),
      javaTemplate: sectionHash(facts.javaTemplate),
    },
    curation: {
      hot100: problem.hot100,
      localSolution: problem.localSolution ?? null,
      systemForms: problem.systemForms,
    },
  };
}

function toSchema5Record(problem) {
  const {
    relativePath,
    primaryPattern,
    curation,
    ...officialProblem
  } = problem;
  return {
    officialProblem,
    localCuration: {
      relativePath,
      primaryPattern,
      hot100: curation.hot100,
      localSolution: curation.localSolution,
      systemForms: curation.systemForms,
    },
  };
}

const { requestedIds, outputPath } = parseArguments();
const curation = JSON.parse(await readFile(curationPath, "utf8"));
if (curation.schemaVersion !== 1) {
  fail(`problem-curation.json: expected schemaVersion 1, found ${curation.schemaVersion}`);
}
if (!Array.isArray(curation.problems) || curation.problems.length !== 111) {
  fail(
    `problem-curation.json: expected 111 curated problems, found ${curation.problems?.length}`,
  );
}

const allProblems = curation.problems;
const allIds = new Set(allProblems.map((problem) => Number(problem.id)));
if (allIds.size !== allProblems.length) {
  fail("problem-curation.json contains duplicate problem ids");
}
if (requestedIds) {
  const absent = [...requestedIds].filter((id) => !allIds.has(id));
  if (absent.length) {
    fail(`Requested ids are not in curation: ${absent.join(", ")}`);
  }
}

const selectedProblems = requestedIds
  ? allProblems.filter((problem) => requestedIds.has(Number(problem.id)))
  : allProblems;
const date = checkedDate();
const questions = await mapWithConcurrency(selectedProblems, 4, async (problem) => {
  const question = await fetchQuestion(problem);
  return buildOfficialRecord(problem, question, date);
});

const hot100Ids = new Set(
  curation.hot100.items.map((item) => Number(item.id)),
);
const existingManifest = requestedIds
  ? JSON.parse(await readFile(outputPath, "utf8"))
  : null;
if (existingManifest && existingManifest.schemaVersion !== PROBLEM_SCHEMA_VERSION) {
  fail(
    `${outputPath}: expected schemaVersion ${PROBLEM_SCHEMA_VERSION}, ` +
    `found ${existingManifest.schemaVersion}`,
  );
}

const recordsById = new Map(
  (existingManifest?.problems ?? []).map((record) => [
    Number(record.officialProblem.id),
    record,
  ]),
);
for (const question of questions) {
  const record = toSchema5Record(question);
  recordsById.set(Number(record.officialProblem.id), record);
}
const records = [...recordsById.values()].sort(
  (left, right) => left.officialProblem.id - right.officialProblem.id,
);
const manifest = {
  schemaVersion: PROBLEM_SCHEMA_VERSION,
  generatedAt: new Date().toISOString(),
  source: {
    endpoint,
    curationPath: path.relative(libraryRoot, curationPath).replaceAll(path.sep, "/"),
    curationSchemaVersion: curation.schemaVersion,
    sourceCheckedAt: date,
    problemCount: records.length,
    hot100Count: records.filter((record) =>
      hot100Ids.has(record.officialProblem.id)).length,
    preservedNonHotCount: records.filter((record) =>
      !hot100Ids.has(record.officialProblem.id)).length,
    note: "题面、示例、约束、标签、签名和复杂度语句均来自 LeetCode；本地分类只保存在 localCuration。",
  },
  problems: records,
};

await writeFile(outputPath, `${JSON.stringify(manifest, null, 2)}\n`, "utf8");
console.log(
  `Wrote ${records.length} official records to ${outputPath} ` +
  `(${manifest.source.hot100Count} Hot 100, ${manifest.source.preservedNonHotCount} preserved).`,
);
