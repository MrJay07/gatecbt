/**
 * npm run review:apply -- <review-file.json>
 *
 * Applies an expert's review decisions (exported from the app's /review page) to data/papers and
 * data/solutions, and appends every decision to data/review-log.json. Nothing is applied if any decision
 * is invalid. Run `npm run validate` and look at the git diff before committing.
 */
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { applyReview, ReviewFile } from "../src/domain/review";
import { Paper, SolutionFile } from "../src/domain/schema";

const root = path.resolve(__dirname, "..");
const arg = process.argv[2];
if (!arg) {
  console.error("Usage: npm run review:apply -- <review-file.json>");
  process.exit(1);
}

const file = ReviewFile.parse(JSON.parse(readFileSync(path.resolve(arg), "utf8")));
const read = (p: string) => JSON.parse(readFileSync(path.join(root, p), "utf8"));
const years = [...new Set(file.decisions.map((d) => d.questionId.slice(2, 6)))];
const papers = Object.fromEntries(years.map((y) => [y, Paper.parse(read(`data/papers/MN${y}.json`))]));
const solutions = Object.fromEntries(
  years.filter((y) => existsSync(path.join(root, `data/solutions/MN${y}.json`))).map((y) => [y, SolutionFile.parse(read(`data/solutions/MN${y}.json`))]),
);
const syllabus = read("data/syllabus/mn-2027.json") as {
  sections: { id: string; areas: { name: string }[] }[];
  extraBuckets: { id: string }[];
};
const topics = {
  areas: new Map(syllabus.sections.flatMap((s) => s.areas.map((a) => [a.name, s.id] as const))),
  buckets: new Set(syllabus.extraBuckets.map((b) => b.id)),
};

const result = applyReview(file, papers, solutions, topics, new Date());
if (result.errors.length) {
  console.error(`Not applied: ${result.errors.length} decision(s) cannot be applied:\n  ${result.errors.join("\n  ")}`);
  process.exit(1);
}

// the files keep the format the importer and merge script write (indent 1, UTF-8)
for (const y of years) {
  writeFileSync(path.join(root, `data/papers/MN${y}.json`), JSON.stringify(result.papers[y], null, 1));
  if (result.solutions[y]) writeFileSync(path.join(root, `data/solutions/MN${y}.json`), `${JSON.stringify(result.solutions[y], null, 1)}\n`);
}
const logPath = path.join(root, "data/review-log.json");
const log = existsSync(logPath) ? (JSON.parse(readFileSync(logPath, "utf8")) as unknown[]) : [];
writeFileSync(logPath, `${JSON.stringify([...log, ...result.log], null, 1)}\n`);

const c = result.changed;
console.log(`Applied ${result.log.length} decision(s) by ${file.reviewer}: ${c.tags} topic(s), ${c.solutions} solution(s) marked expert-reviewed, ${c.texts} text version(s) verified.`);
console.log("Decisions marked 'needs-correction' and notes are in data/review-log.json for follow-up. Now run npm run validate and review the diff.");
