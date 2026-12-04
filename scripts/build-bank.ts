/**
 * Publishes the question bank for the browser: public/bank/data/*.json (generated, git-ignored).
 * Runs automatically before `next dev` and `next build`.
 */
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { Paper, SolutionFile } from "../src/domain/schema";
import { validateAll } from "../src/domain/validate";
import { renderSolutionFile } from "./renderSolutions";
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
  if (data.solutions[String(y.year)]) {
    // worked solutions are published with their Markdown + LaTeX already rendered to HTML
    const { file, errors: renderErrors } = renderSolutionFile(SolutionFile.parse(data.solutions[String(y.year)]));
    if (renderErrors.length) {
      console.error(`build-bank: maths in MN${y.year} solutions did not typeset:\n  ${renderErrors.join("\n  ")}`);
      process.exit(1);
    }
    writeFileSync(path.join(out, `MN${y.year}.solutions.json`), JSON.stringify(file));
  }
}
// light catalog for the test-setup page: what the builder needs to count and pick questions, without snapshots or keys
const catalog = years.flatMap((y) =>
  y.available
    ? Paper.parse(data.papers[String(y.year)]).questions.map((q) => ({
        id: q.id,
        year: q.year,
        section: q.section,
        paperQno: q.paperQno,
        type: q.type,
        marks: q.marks,
        group: q.group,
        key: { kind: q.key.kind },
        tags: q.tags,
      }))
    : [],
);
writeFileSync(path.join(out, "index.json"), JSON.stringify({ generatedAt: new Date().toISOString(), years, reference, syllabus, catalog }));

// search index: the text taken from the born-digital papers' own text layer, normalised for matching
// (NFKC maps mathematical italic letters to plain ones; case and runs of spaces are folded)
const search = years.flatMap((y) =>
  y.available
    ? Paper.parse(data.papers[String(y.year)]).questions.flatMap((q) =>
        q.text ? [{ id: q.id, t: q.text.stem.normalize("NFKC").toLowerCase().replace(/\s+/g, " ") }] : [],
      )
    : [],
);
writeFileSync(path.join(out, "search.json"), JSON.stringify(search));
console.log(`build-bank: ${years.filter((y) => y.available).length} year(s) published to public/bank/data`);
