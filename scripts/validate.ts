/**
 * npm run validate — checks every data file and prints a completeness report.
 * Exit code 1 only on errors (broken data). Incomplete years are reported, not fatal.
 */
import { existsSync, readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { type DataSet, validateAll } from "../src/domain/validate";

const root = path.resolve(__dirname, "..");
const readJson = (p: string) => JSON.parse(readFileSync(p, "utf8"));
const listJson = (dir: string) => (existsSync(dir) ? readdirSync(dir).filter((f) => f.endsWith(".json")) : []);

export function loadDataSet(): DataSet {
  const rules: Record<string, unknown> = {};
  for (const f of listJson(path.join(root, "data/rules"))) rules[f.replace(/\.json$/, "")] = readJson(path.join(root, "data/rules", f));
  const papers: Record<string, unknown> = {};
  for (const f of listJson(path.join(root, "data/papers"))) papers[f.replace(/^MN|\.json$/g, "")] = readJson(path.join(root, "data/papers", f));
  const solutions: Record<string, unknown> = {};
  for (const f of listJson(path.join(root, "data/solutions"))) solutions[f.replace(/^MN|\.json$/g, "")] = readJson(path.join(root, "data/solutions", f));
  return {
    syllabus: readJson(path.join(root, "data/syllabus/mn-2027.json")),
    rules,
    papers,
    solutions,
    imageExists: (src) => existsSync(path.join(root, "public", src.replace(/^\//, ""))),
  };
}

if (require.main === module) {
  const report = validateAll(loadDataSet());
  const errors = report.findings.filter((f) => f.level === "error");
  const incomplete = report.findings.filter((f) => f.level === "incomplete");
  console.log("\nGATE MN question bank — validation report\n");
  console.log("Year  Questions  Keys missing  Solutions  Rules               Status");
  for (const y of report.years) {
    console.log(
      `${y.year}  ${`${y.questions}/${y.expected}`.padEnd(9)}  ${String(y.keysMissing).padEnd(12)}  ${String(y.solutions).padEnd(9)}  ${y.rules.padEnd(18)}  ${y.status}`,
    );
  }
  const byWhere = new Map<string, number>();
  for (const f of incomplete) byWhere.set(f.where.split("-")[0], (byWhere.get(f.where.split("-")[0]) ?? 0) + 1);
  console.log(`\nIncomplete items: ${incomplete.length} (not fatal). Run with --verbose to list them.`);
  if (process.argv.includes("--verbose")) for (const f of incomplete) console.log(`  · ${f.where}: ${f.message}`);
  if (errors.length) {
    console.error(`\n${errors.length} error(s):`);
    for (const e of errors) console.error(`  ✗ ${e.where}: ${e.message}`);
    process.exit(1);
  }
  console.log("\nNo data errors.");
}
