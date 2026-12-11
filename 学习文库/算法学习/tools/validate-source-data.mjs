import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

import {
  PROBLEM_SCHEMA_VERSION,
  flattenProblemBank,
} from "./problem-schema.mjs";

const scriptDirectory = path.dirname(fileURLToPath(import.meta.url));
const libraryRoot = path.resolve(scriptDirectory, "..");
const rawManifest = JSON.parse(await readFile(path.join(libraryRoot, "problems.json"), "utf8"));
const failures = [];

function fail(problem, message) {
  failures.push(`${problem.id}-${problem.slug}: ${message}`);
}

function parseFrontMatter(markdown) {
  const match = markdown.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n/);
  if (!match) {
    return null;
  }
  const result = {};
  for (const line of match[1].split(/\r?\n/)) {
    const keyValue = line.match(/^([A-Za-z][A-Za-z0-9]*):\s*(.*)$/);
    if (!keyValue) continue;
    const [, key, raw] = keyValue;
    try {
      result[key] = JSON.parse(raw);
    } catch {
      result[key] = raw;
    }
  }
  return result;
}

function bodyOf(markdown, heading) {
  const escaped = heading.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const match = new RegExp(`^(#{2,4}) ${escaped}\\s*$([\\s\\S]*?)(?=^#{1,4}\\s+|(?![\\s\\S]))`, "m").exec(markdown);
  return match?.[2]?.trim() ?? null;
}

function bodyOfAny(markdown, headings) {
  for (const heading of headings) {
    const body = bodyOf(markdown, heading);
    if (body) return body;
  }
  return null;
}

function normalized(value) {
  return value
    .replace(/\r/g, "")
    .replace(/[ \t]+$/gm, "")
    .replace(/\n{3,}/g, "\n\n")
    .trim();
}

function sameArray(left, right) {
  return JSON.stringify(left) === JSON.stringify(right);
}

function normalizeConstraintMarkdown(value) {
  return String(value)
    .replace(/<[^>]+>/g, "")
    .replace(/[`*_\\]/g, "")
    .replace(/\s+/g, "");
}

function expectedJavaType(type) {
  const types = {
    integer: "int",
    "integer[]": "int[]",
    "integer[][]": "int[][]",
    character: "char",
    "character[][]": "char[][]",
    string: "String",
    "string[]": "String[]",
    boolean: "boolean",
    double: "double",
    void: "void",
    ListNode: "ListNode",
    "ListNode[]": "ListNode[]",
    TreeNode: "TreeNode",
    "list<integer>": "List<Integer>",
    "list<string>": "List<String>",
    "list<list<integer>>": "List<List<Integer>>",
    "list<list<string>>": "List<List<String>>",
  };
  return types[type] ?? type;
}

function normalizeJavaType(type) {
  return type
    .replace(/\b(?:java\.util\.)/g, "")
    .replace(/\s+/g, "")
    .replace(/\?extends/g, "?");
}

function validateMethodSignature(problem, source, method) {
  const expression = new RegExp(`\\bpublic\\s+([A-Za-z0-9_.$<>?, \\[\\]]+)\\s+${method.name}\\s*\\(([^)]*)\\)`);
  const match = expression.exec(source);
  if (!match) {
    fail(problem, `public Java method signature missing: ${method.name}`);
    return;
  }
  const actualReturn = normalizeJavaType(match[1]);
  const officialMatch = expression.exec(problem.javaTemplate ?? "");
  const expectedReturn = officialMatch
    ? normalizeJavaType(officialMatch[1])
    : normalizeJavaType(expectedJavaType(method.return?.type ?? "void"));
  if (actualReturn !== expectedReturn) {
    fail(problem, `${method.name} return type mismatch: expected ${expectedReturn}, found ${actualReturn}`);
  }
  const actualParams = match[2].trim()
    ? match[2].split(",").map((param) => normalizeJavaType(param.trim().replace(/\s+[A-Za-z_$][\w$]*$/, "")))
    : [];
  const expectedParams = officialMatch
    ? (officialMatch[2].trim()
      ? officialMatch[2].split(",").map((param) => normalizeJavaType(param.trim().replace(/\s+[A-Za-z_$][\w$]*$/, "")))
      : [])
    : (method.params ?? []).map((param) => normalizeJavaType(expectedJavaType(param.type)));
  if (!sameArray(actualParams, expectedParams)) {
    fail(problem, `${method.name} parameter types mismatch: expected ${expectedParams.join(",")}, found ${actualParams.join(",")}`);
  }
}

const manifest = flattenProblemBank(rawManifest);
if (manifest.schemaVersion !== PROBLEM_SCHEMA_VERSION) {
  failures.push(
    `manifest: expected schemaVersion ${PROBLEM_SCHEMA_VERSION}, found ${manifest.schemaVersion}`,
  );
}
if (manifest.problems.length !== 111) {
  failures.push(`manifest: expected 111 problems, found ${manifest.problems.length}`);
}

const ids = manifest.problems.map((problem) => problem.id);
if (new Set(ids).size !== ids.length) {
  failures.push("manifest: duplicate problem ids");
}

for (const problem of manifest.problems) {
  if (!Array.isArray(problem.officialExamples) || problem.officialExamples.length === 0) {
    fail(problem, "structured official examples are missing");
  } else {
    for (const [index, example] of problem.officialExamples.entries()) {
      if (typeof example.input !== "string" || typeof example.output !== "string") {
        fail(problem, `official example ${index + 1} is missing input or output`);
      }
    }
  }
  const contentHash = createHash("sha256")
    .update(problem.translatedContentHtml ?? "", "utf8")
    .digest("hex");
  if (contentHash !== problem.sourceContentSha256) {
    fail(problem, "manifest HTML does not match sourceContentSha256");
  }
  if (!Array.isArray(problem.officialTags)) {
    fail(problem, "official tags are missing");
  }
  if (!Array.isArray(problem.constraints)) {
    fail(problem, "normalized constraints are missing");
  } else {
    const listItemCount = [
      ...String(problem.constraintsHtml ?? "").matchAll(/<li\b[^>]*>[\s\S]*?<\/li>/gi),
    ].length;
    if (listItemCount > 0 && problem.constraints.length !== listItemCount) {
      fail(
        problem,
        `normalized constraints count mismatch: expected ${listItemCount}, found ${problem.constraints.length}`,
      );
    }
    for (const constraint of problem.constraints) {
      if (/^[\s\d.,^*/+\-]+$/.test(String(constraint))) {
        fail(problem, `normalized constraint looks truncated: ${JSON.stringify(constraint)}`);
      }
    }
  }
  if (!["required", "advanced-only", "not-specified"].includes(problem.complexity?.status)) {
    fail(problem, "complexity status is missing or invalid");
  }

  if (problem.relativePath === null) {
    if (problem.curation?.localSolution) {
      fail(problem, "fact-only record unexpectedly has a local solution");
    }
    continue;
  }
  if (typeof problem.relativePath !== "string" || problem.relativePath.length === 0) {
    fail(problem, "relativePath must be a non-empty string or null");
    continue;
  }

  const filePath = path.join(libraryRoot, ...problem.relativePath.split("/"));
  const bytes = await readFile(filePath);
  if (bytes.length >= 3 && bytes[0] === 0xef && bytes[1] === 0xbb && bytes[2] === 0xbf) {
    fail(problem, "UTF-8 BOM detected");
  }
  const markdown = bytes.toString("utf8");
  const frontMatter = parseFrontMatter(markdown);
  if (!frontMatter) {
    fail(problem, "front matter missing");
    continue;
  }

  const scalarFields = [
    ["schemaVersion", 3],
    ["leetcodeId", problem.id],
    ["slug", problem.slug],
    ["titleCn", problem.titleCn],
    ["titleEn", problem.titleEn],
    ["difficulty", problem.difficulty],
    ["sourceUrl", problem.sourceUrl],
    ["sourceCheckedAt", problem.sourceCheckedAt],
    ["sourceContentSha256", problem.sourceContentSha256],
    ["primaryPattern", problem.primaryPattern],
  ];
  for (const [field, expected] of scalarFields) {
    if (frontMatter[field] !== expected) {
      fail(problem, `front matter ${field} mismatch`);
    }
  }
  if (!new RegExp(`^#\\s+${problem.id}\\.`, "m").test(markdown)) {
    fail(problem, "canonical title missing");
  }

  const actualDescription = bodyOfAny(markdown, [
    "官方题意（LeetCode 中文题面）",
    "官方题面原句",
  ]);
  const actualExamples = bodyOf(markdown, "官方示例");
  const actualConstraints = bodyOf(markdown, "官方约束");
  if (!actualDescription) {
    fail(problem, "official statement section missing");
  }
  if (!actualExamples) {
    fail(problem, "official examples section missing");
  }
  if (!actualConstraints) {
    fail(problem, "official constraints section missing");
  } else {
    const normalizedConstraints = normalizeConstraintMarkdown(actualConstraints);
    for (const constraint of problem.constraints) {
      if (!normalizedConstraints.includes(normalizeConstraintMarkdown(constraint))) {
        fail(problem, `official constraints section is missing: ${constraint}`);
      }
    }
  }
  const hintSection = bodyOfAny(markdown, [
    "官方额外提示（答案侧）",
    "官方额外提示",
  ]);
  if (!hintSection) {
    fail(problem, "official hints section missing");
  }

  if (markdown.includes("## 唯一顺序：七阶段、九次交接")) {
    const phaseHeadings = [
      "## 阶段 1｜交接 1：原题事实",
      "## 阶段 2｜交接 2：人话扩写",
      "## 阶段 3｜交接 3：对象",
      "## 阶段 3｜交接 4：最笨但正确的过程",
      "## 阶段 3｜交接 5：第一次变化与答案确定时刻",
      "## 阶段 4｜交接 6：数据范围与慢过程预算",
      "## 阶段 5｜交接 7：第二次变化",
      "## 阶段 6｜交接 8：候选比较与方向确认",
      "## 阶段 7｜交接 9：状态、更新顺序、不变量、代码、反例",
    ];
    let previousIndex = markdown.indexOf("## 唯一顺序：七阶段、九次交接");
    for (const heading of phaseHeadings) {
      const index = markdown.indexOf(heading, previousIndex + 1);
      if (index < 0) {
        fail(problem, `seven-stage heading missing or out of order: ${heading}`);
        continue;
      }
      previousIndex = index;
    }
  }

  const submissionMatch = /### LeetCode 可直接提交代码[\s\S]*?```java\s*\n([\s\S]*?)\n```/.exec(markdown);
  const demoMatch = /### 本地可运行示例[\s\S]*?```java\s*\n([\s\S]*?)\n```/.exec(markdown);
  if (!submissionMatch) {
    fail(problem, "submission Java block missing");
  } else {
    const submission = submissionMatch[1];
    const expectedClass = problem.signature?.classname ?? "Solution";
    if (!new RegExp(`\\bclass\\s+${expectedClass}\\b`).test(submission)) {
      fail(problem, `submission class ${expectedClass} missing`);
    }
    if (/\bstatic\s+void\s+main\s*\(/.test(submission)) {
      fail(problem, "submission block contains main");
    }
    if (/\bclass\s+(?:ListNode|TreeNode)\b/.test(submission)) {
      fail(problem, "submission block redefines a platform-managed node type");
    }
    const methods = problem.signature?.methods
      ?? (problem.signature?.name ? [{
        name: problem.signature.name,
        params: problem.signature.params,
        return: problem.signature.return,
      }] : []);
    for (const method of methods) {
      validateMethodSignature(problem, submission, method);
    }
    if (problem.signature?.classname) {
      const constructorExpression = new RegExp(`\\bpublic\\s+${problem.signature.classname}\\s*\\(([^)]*)\\)`);
      const constructor = constructorExpression.exec(submission);
      if (!constructor) {
        fail(problem, `public constructor missing: ${problem.signature.classname}`);
      } else {
        const actualParams = constructor[1].trim()
          ? constructor[1].split(",").map((param) => normalizeJavaType(param.trim().replace(/\s+[A-Za-z_$][\w$]*$/, "")))
          : [];
        const officialConstructor = constructorExpression.exec(problem.javaTemplate ?? "");
        const expectedParams = officialConstructor
          ? (officialConstructor[1].trim()
            ? officialConstructor[1].split(",").map((param) => normalizeJavaType(param.trim().replace(/\s+[A-Za-z_$][\w$]*$/, "")))
            : [])
          : (problem.signature.constructor?.params ?? [])
            .map((param) => normalizeJavaType(expectedJavaType(param.type)));
        if (!sameArray(actualParams, expectedParams)) {
          fail(problem, `${problem.signature.classname} constructor parameter types mismatch`);
        }
      }
    }
  }
  if (!demoMatch || !/\bstatic\s+void\s+main\s*\(/.test(demoMatch[1])) {
    fail(problem, "runnable demo main missing");
  }
}

console.log(`Manifest problems: ${manifest.problems.length}`);
console.log(`Source validation failures: ${failures.length}`);
if (failures.length) {
  for (const failure of failures) console.error(`- ${failure}`);
  process.exitCode = 1;
} else {
  console.log("Official source metadata and available local document sections are consistent.");
}
