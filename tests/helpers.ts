import { readFileSync } from "node:fs";
import { type Key, type Question, RuleSet } from "@/domain/schema";

export function loadRules(id: string): RuleSet {
  const raw = readFileSync(new URL(`../data/rules/${id}.json`, import.meta.url), "utf8");
  return RuleSet.parse(JSON.parse(raw));
}

let seq = 0;
/** Minimal valid question for unit tests. */
export function makeQ(p: Partial<Question> & { year?: number; paperQno?: number; key?: Key } = {}): Question {
  const year = p.year ?? 2026;
  const section = p.section ?? "MN";
  const paperQno = p.paperQno ?? ++seq;
  return {
    id: p.id ?? (`MN${year}-${section}-Q${paperQno}` as Question["id"]),
    year,
    section,
    paperQno,
    type: p.type ?? "MCQ",
    marks: p.marks ?? 1,
    optionsCount: 4,
    group: p.group ?? null,
    snapshot: [],
    figures: [],
    text: null,
    key: p.key ?? { kind: "option", value: "A" },
    keySource: { file: "test.pdf", page: 1, method: "image-read", status: "machine-checked" },
    tags: p.tags ?? [{ section: "5", area: "Mine Ventilation", confidence: "high", status: "auto" }],
    flags: p.flags ?? [],
  };
}
