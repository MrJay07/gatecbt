/**
 * Post-test analysis: totals, section / topic / year tables, strongest and weakest topics, and the
 * per-question review list. Pure functions over the attempt, its questions and its score.
 *
 * Definitions used throughout:
 *  - evaluated:  scored against a usable official key (excludes "not evaluated" and marks-to-all);
 *  - attempted:  a saved answer that counted (correct, wrong, or a linked second question that was not evaluated);
 *  - accuracy:   correct ÷ (correct + wrong);
 *  - score %:    net marks ÷ maximum marks of the evaluated questions (marks-to-all included in both).
 */
import type { AttemptState, QStatus } from "./attempt";
import type { AttemptScore, QuestionResult, Response } from "./scoring";
import type { Question, SectionCode } from "./schema";
import type { TestDefinition } from "./testBuilder";

export interface Tally {
  questions: number;
  evaluated: number;
  attempted: number;
  correct: number;
  wrong: number;
  unattempted: number;
  mta: number;
  notEvaluated: number;
  marks: number;
  maxMarks: number;
  timeMs: number;
}

const emptyTally = (): Tally => ({ questions: 0, evaluated: 0, attempted: 0, correct: 0, wrong: 0, unattempted: 0, mta: 0, notEvaluated: 0, marks: 0, maxMarks: 0, timeMs: 0 });

export const accuracy = (t: Tally): number | null => (t.correct + t.wrong ? t.correct / (t.correct + t.wrong) : null);
export const scorePct = (t: Tally): number | null => (t.maxMarks ? t.marks / t.maxMarks : null);

/** A topic needs this many evaluated questions before it is called strong or weak. */
export const MIN_FOR_STRENGTH = 3;

export type TopicKind = "area" | "ga" | "low-confidence" | "out-of-syllabus" | "untagged";

export interface TopicRow extends Tally {
  key: string;
  kind: TopicKind;
  /** Syllabus section id ("1".."6") for areas; null for the other rows. */
  sectionId: string | null;
  label: string;
  /** Enough evaluated questions to rank (areas and General Aptitude only). */
  rankable: boolean;
}

export interface ReviewItem {
  q: Question;
  result: QuestionResult;
  /** Number as shown in the test ("Q.7", or "Mining Engineering Q.7" when there are several sections). */
  shownNo: string;
  sectionName: string;
  sectionIndex: number;
  indexInSection: number;
  status: QStatus;
  /** The saved answer (also when it did not count, e.g. answered-and-marked where the rules exclude it). */
  saved: Response | null;
  /** False when a saved answer was not counted because of its status. */
  counted: boolean;
  timeMs: number;
  visits: number;
  topicKey: string;
}

export interface Analysis {
  overall: Tally;
  bySection: (Tally & { code: SectionCode; name: string })[];
  byTopic: TopicRow[];
  byYear: (Tally & { year: number })[];
  strongest: TopicRow[];
  weakest: TopicRow[];
  items: ReviewItem[];
  /** Wall-clock time from start to submission (capped at the deadline). */
  timeUsedMs: number;
  durationMs: number;
}

function add(t: Tally, r: QuestionResult, timeMs: number) {
  t.questions++;
  t.timeMs += timeMs;
  t.marks += r.marks;
  t.maxMarks += r.maxMarks;
  switch (r.outcome) {
    case "correct":
      t.correct++;
      t.attempted++;
      t.evaluated++;
      break;
    case "wrong":
      t.wrong++;
      t.attempted++;
      t.evaluated++;
      break;
    case "linked-not-evaluated":
      t.attempted++;
      t.evaluated++;
      break;
    case "unattempted":
      t.unattempted++;
      t.evaluated++;
      break;
    case "mta":
      t.mta++;
      break;
    case "not-evaluated":
      t.notEvaluated++;
      break;
  }
}

const round = (t: Tally): Tally => ({ ...t, marks: Math.round(t.marks * 1e6) / 1e6 });

export function topicOf(q: Question): { key: string; kind: TopicKind; sectionId: string | null; label: string } {
  const tag = q.tags[0];
  if (!tag) return { key: "untagged", kind: "untagged", sectionId: null, label: "No topic tag" };
  if (tag.section === "GA") return { key: "ga", kind: "ga", sectionId: null, label: "General Aptitude" };
  if (tag.section === "OUT") return { key: "out", kind: "out-of-syllabus", sectionId: null, label: "Not in the 2027 syllabus" };
  if (tag.confidence === "low") return { key: "low", kind: "low-confidence", sectionId: null, label: "Topic uncertain (low-confidence tag)" };
  return { key: `area:${tag.area}`, kind: "area", sectionId: tag.section, label: tag.area };
}

const KIND_ORDER: Record<TopicKind, number> = { ga: 0, area: 1, "low-confidence": 2, "out-of-syllabus": 3, untagged: 4 };

export function analyseAttempt(p: {
  test: TestDefinition;
  state: AttemptState;
  questions: ReadonlyMap<string, Question>;
  score: AttemptScore;
  countsAsAnswer: (q: Question) => boolean;
  /** Syllabus area names in syllabus order, for ordering the topic table. */
  areaOrder?: readonly string[];
}): Analysis {
  const { test, state, questions, score } = p;
  const resultById = new Map(score.results.map((r) => [r.questionId, r]));
  const overall = emptyTally();
  const sections = new Map<SectionCode, Tally & { code: SectionCode; name: string }>();
  const topics = new Map<string, TopicRow>();
  const years = new Map<number, Tally & { year: number }>();
  const items: ReviewItem[] = [];
  const several = test.sections.length > 1;

  test.sections.forEach((sec, si) => {
    sec.questionIds.forEach((id, i) => {
      const q = questions.get(id);
      const r = resultById.get(id);
      if (!q || !r) return;
      const st = state.q[id];
      const timeMs = st?.timeMs ?? 0;
      const topic = topicOf(q);
      add(overall, r, timeMs);
      if (!sections.has(sec.code)) sections.set(sec.code, { ...emptyTally(), code: sec.code, name: sec.name });
      add(sections.get(sec.code)!, r, timeMs);
      if (!topics.has(topic.key)) topics.set(topic.key, { ...emptyTally(), ...topic, rankable: false });
      add(topics.get(topic.key)!, r, timeMs);
      if (!years.has(q.year)) years.set(q.year, { ...emptyTally(), year: q.year });
      add(years.get(q.year)!, r, timeMs);
      const saved = st?.saved ?? null;
      items.push({
        q,
        result: r,
        shownNo: several ? `${sec.name} Q.${i + 1}` : `Q.${i + 1}`,
        sectionName: sec.name,
        sectionIndex: si,
        indexInSection: i,
        status: st?.status ?? "notVisited",
        saved,
        counted: saved !== null && (st?.status === "answered" || (st?.status === "answeredMarked" && p.countsAsAnswer(q))),
        timeMs,
        visits: st?.visits ?? 0,
        topicKey: topic.key,
      });
    });
  });

  const areaIndex = new Map((p.areaOrder ?? []).map((a, i) => [a, i]));
  const byTopic = [...topics.values()]
    .map((t) => ({ ...round(t), rankable: (t.kind === "area" || t.kind === "ga") && t.evaluated >= MIN_FOR_STRENGTH }) as TopicRow)
    .sort(
      (a, b) =>
        KIND_ORDER[a.kind] - KIND_ORDER[b.kind] ||
        (a.sectionId ?? "").localeCompare(b.sectionId ?? "") ||
        (areaIndex.get(a.label) ?? 99) - (areaIndex.get(b.label) ?? 99) ||
        a.label.localeCompare(b.label),
    );

  // strongest / weakest: only topics with enough evaluated questions, and never the same topic in both lists
  const ranked = byTopic.filter((t) => t.rankable).sort((a, b) => (scorePct(b) ?? 0) - (scorePct(a) ?? 0) || b.evaluated - a.evaluated);
  const n = Math.min(3, Math.floor(ranked.length / 2));
  const strongest = ranked.slice(0, n);
  const weakest = n ? ranked.slice(-n).reverse() : [];

  const started = state.startedAt ?? 0;
  const ended = Math.min(state.submittedAt ?? started, state.deadline ?? Number.POSITIVE_INFINITY);
  return {
    overall: round(overall),
    bySection: [...sections.values()].map((t) => ({ ...t, ...round(t) })),
    byTopic,
    byYear: [...years.values()].sort((a, b) => a.year - b.year).map((t) => ({ ...t, ...round(t) })),
    strongest,
    weakest,
    items,
    timeUsedMs: Math.max(0, ended - started),
    durationMs: state.durationMs,
  };
}
