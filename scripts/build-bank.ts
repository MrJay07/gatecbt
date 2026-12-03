/**
 * Publishes the question bank for the browser: public/bank/data/*.json (generated, git-ignored).
 * Runs automatically before `next dev` and `next build`.
 */
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { validateAll } from "../src/domain/validate";
import { loadDataSet } from "./validate";

const root = path.resolve(__dirname, "..");
const out = path.join(root, "public/bank/data");
mkdirSync(out, { recursive: true });

const data = loadDataSet();
const report = validateAll(data);
const errors = report.findings.filter((f) => f.level === "error");
if (errors.length) {
  console.error(`build-bank: ${errors.length} data error(s); run npm run validate for details.`);
  process.exit(1);
}

const reference = data.rules["GATE2027-reference"];
const syllabus = JSON.parse(readFileSync(path.join(root, "data/syllabus/mn-2027.json"), "utf8"));
const years = report.years.map((y) => ({ ...y, available: Boolean(data.papers[String(y.year)]) }));

for (const y of years) {
  if (!y.available) continue;
  const bundle = { paper: data.papers[String(y.year)], rules: data.rules[`MN${y.year}`], reference };
  writeFileSync(path.join(out, `MN${y.year}.json`), JSON.stringify(bundle));
  if (data.solutions[String(y.year)]) writeFileSync(path.join(out, `MN${y.year}.solutions.json`), JSON.stringify(data.solutions[String(y.year)]));
}
writeFileSync(path.join(out, "index.json"), JSON.stringify({ generatedAt: new Date().toISOString(), years, reference, syllabus }));
console.log(`build-bank: ${years.filter((y) => y.available).length} year(s) published to public/bank/data`);
