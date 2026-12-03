/**
 * The exam-taking state machine: question states, saving rules, navigation and the deadline.
 *
 * Verified on the reference mock (by clicking):
 *  - First visit turns a question "Not Answered".
 *  - Save & Next saves (green) or records Not Answered; Mark for Review & Next gives purple / purple+tick.
 *  - Jumping via the palette does NOT save the current selection.
 *  - Clicking the chosen MCQ option again deselects it.
 *  - "Previous" is not shown on the first question of a section.
 *  - Save & Next on the last question of a section goes to the first question of the next section (instructions item 12).
 * Not yet verified (kept configurable, see NavConfig): the remaining edge behaviours.
 */
import type { OptionLetter, QuestionType, SectionCode } from "./schema";
import { isAnswered, type Response } from "./scoring";

export type QStatus = "notVisited" | "notAnswered" | "answered" | "marked" | "answeredMarked";

export interface NavConfig {
  /** UNVERIFIED: does Clear Response remove the saved answer immediately (true) or only the on-screen selection (false)? */
  clearResponseRemovesSaved: boolean;
  /** UNVERIFIED: does "Previous" save the current selection? */
  previousSaves: boolean;
  /** UNVERIFIED: where Save & Next goes from the very last question of the last section. */
  afterLastQuestion: "first-question" | "stay";
  /** UNVERIFIED: is an unsaved selection kept when time runs out? */
  keepDraftOnTimeUp: boolean;
}

export const DEFAULT_NAV: NavConfig = {
  clearResponseRemovesSaved: true,
  previousSaves: false,
  afterLastQuestion: "first-question",
  keepDraftOnTimeUp: false,
};

export interface AttemptSection {
  code: SectionCode;
  name: string;
  questionIds: string[];
}

export interface QState {
  status: QStatus;
  saved: Response | null;
  timeMs: number;
  visits: number;
}

export interface AttemptState {
  version: 1;
  id: string;
  testId: string;
  sections: AttemptSection[];
  types: Record<string, QuestionType>;
  phase: "not-started" | "in-progress" | "submitted";
  durationMs: number;
  startedAt: number | null;
  deadline: number | null;
  submitLocked: boolean;
  cursor: { section: number; index: number };
  sectionCursor: number[];
  draft: Response | null;
  q: Record<string, QState>;
  lastTickAt: number | null;
  submittedAt: number | null;
  submitReason: "user" | "time-up" | null;
  nav: NavConfig;
}

export type AttemptAction =
  | { type: "start"; now: number }
  | { type: "selectOption"; letter: OptionLetter; now: number }
  | { type: "setNat"; text: string; now: number }
  | { type: "clearResponse"; now: number }
  | { type: "saveAndNext"; now: number }
  | { type: "markAndNext"; now: number }
  | { type: "goto"; section: number; index: number; now: number }
  | { type: "gotoSection"; section: number; now: number }
  | { type: "previous"; now: number }
  | { type: "tick"; now: number }
  | { type: "submit"; now: number };

export function createAttempt(p: {
  id: string;
  testId: string;
  sections: AttemptSection[];
  types: Record<string, QuestionType>;
  durationMinutes: number;
  submitLocked: boolean;
  nav?: Partial<NavConfig>;
}): AttemptState {
  if (!p.sections.length || p.sections.some((s) => !s.questionIds.length)) throw new Error("Every section needs at least one question");
  const q: Record<string, QState> = {};
  for (const s of p.sections) for (const id of s.questionIds) q[id] = { status: "notVisited", saved: null, timeMs: 0, visits: 0 };
  return {
    version: 1,
    id: p.id,
    testId: p.testId,
    sections: p.sections,
    types: p.types,
    phase: "not-started",
    durationMs: Math.round(p.durationMinutes * 60_000),
    startedAt: null,
    deadline: null,
    submitLocked: p.submitLocked,
    cursor: { section: 0, index: 0 },
    sectionCursor: p.sections.map(() => 0),
    draft: null,
    q,
    lastTickAt: null,
    submittedAt: null,
    submitReason: null,
    nav: { ...DEFAULT_NAV, ...p.nav },
  };
}

export function currentQuestionId(s: AttemptState): string {
  return s.sections[s.cursor.section].questionIds[s.cursor.index];
}

const cloneResponse = (r: Response | null): Response | null =>
  r === null ? null : r.kind === "options" ? { kind: "options", values: [...r.values] } : { ...r };

function enter(s: AttemptState, section: number, index: number): AttemptState {
  const id = s.sections[section].questionIds[index];
  const cur = s.q[id];
  const sectionCursor = [...s.sectionCursor];
  sectionCursor[section] = index;
  return {
    ...s,
    cursor: { section, index },
    sectionCursor,
    draft: cloneResponse(cur.saved),
    q: { ...s.q, [id]: { ...cur, status: cur.status === "notVisited" ? "notAnswered" : cur.status, visits: cur.visits + 1 } },
  };
}

function finish(s: AttemptState, now: number, reason: "user" | "time-up"): AttemptState {
  let next = s;
  if (reason === "time-up" && s.nav.keepDraftOnTimeUp && isAnswered(s.draft)) next = commit(s, "answered");
  return { ...next, phase: "submitted", submittedAt: now, submitReason: reason, lastTickAt: null };
}

/** Add elapsed time to the current question; end the attempt if the deadline has passed. */
function account(s: AttemptState, now: number): AttemptState {
  if (s.phase !== "in-progress" || s.lastTickAt === null || s.deadline === null) return s;
  const until = Math.min(now, s.deadline);
  const delta = Math.max(0, until - s.lastTickAt);
  const id = currentQuestionId(s);
  const next: AttemptState = { ...s, lastTickAt: now, q: { ...s.q, [id]: { ...s.q[id], timeMs: s.q[id].timeMs + delta } } };
  return now >= s.deadline ? finish(next, s.deadline, "time-up") : next;
}

function commit(s: AttemptState, kind: "answered" | "marked"): AttemptState {
  const id = currentQuestionId(s);
  const has = isAnswered(s.draft);
  const status: QStatus = kind === "answered" ? (has ? "answered" : "notAnswered") : has ? "answeredMarked" : "marked";
  return { ...s, q: { ...s.q, [id]: { ...s.q[id], saved: has ? cloneResponse(s.draft) : null, status } } };
}

function moveNext(s: AttemptState): AttemptState {
  const { section, index } = s.cursor;
  if (index + 1 < s.sections[section].questionIds.length) return enter(s, section, index + 1);
  if (section + 1 < s.sections.length) return enter(s, section + 1, 0);
  return s.nav.afterLastQuestion === "first-question" ? enter(s, 0, 0) : enter(s, section, index);
}

export function canSubmit(s: AttemptState, now: number): boolean {
  if (s.phase !== "in-progress") return false;
  return !s.submitLocked || (s.deadline !== null && now >= s.deadline);
}

export function attemptReducer(state: AttemptState, action: AttemptAction): AttemptState {
  if (action.type === "start") {
    if (state.phase !== "not-started") return state;
    const started: AttemptState = { ...state, phase: "in-progress", startedAt: action.now, deadline: action.now + state.durationMs, lastTickAt: action.now };
    return enter(started, 0, 0);
  }
  if (state.phase !== "in-progress") return state;
  const s = account(state, action.now);
  if (s.phase !== "in-progress") return s; // time ran out before this action
  const id = currentQuestionId(s);
  const type = s.types[id];

  switch (action.type) {
    case "tick":
      return s;
    case "selectOption": {
      if (type === "MSQ") {
        const values = s.draft?.kind === "options" ? s.draft.values : [];
        const nextValues = values.includes(action.letter) ? values.filter((v) => v !== action.letter) : [...values, action.letter].sort();
        return { ...s, draft: nextValues.length ? { kind: "options", values: nextValues } : null };
      }
      if (type === "MCQ") {
        const same = s.draft?.kind === "option" && s.draft.value === action.letter;
        return { ...s, draft: same ? null : { kind: "option", value: action.letter } };
      }
      return s;
    }
    case "setNat":
      return type === "NAT" ? { ...s, draft: action.text === "" ? null : { kind: "nat", text: action.text } } : s;
    case "clearResponse": {
      if (!s.nav.clearResponseRemovesSaved) return { ...s, draft: null };
      const cur = s.q[id];
      const status: QStatus = cur.status === "answered" ? "notAnswered" : cur.status === "answeredMarked" ? "marked" : cur.status;
      return { ...s, draft: null, q: { ...s.q, [id]: { ...cur, saved: null, status } } };
    }
    case "saveAndNext":
      return moveNext(commit(s, "answered"));
    case "markAndNext":
      return moveNext(commit(s, "marked"));
    case "goto": {
      const sec = s.sections[action.section];
      if (!sec || action.index < 0 || action.index >= sec.questionIds.length) return s;
      return enter(s, action.section, action.index);
    }
    case "gotoSection": {
      if (!s.sections[action.section]) return s;
      return enter(s, action.section, s.sectionCursor[action.section]);
    }
    case "previous": {
      if (s.cursor.index === 0) return s;
      const saved = s.nav.previousSaves ? commit(s, "answered") : s;
      return enter(saved, s.cursor.section, s.cursor.index - 1);
    }
    case "submit":
      return canSubmit(s, action.now) ? finish(s, action.now, "user") : s;
  }
}

export interface SectionSummary {
  code: SectionCode;
  name: string;
  total: number;
  answered: number;
  notAnswered: number;
  notVisited: number;
  marked: number;
  answeredMarked: number;
}

export function sectionSummaries(s: AttemptState): SectionSummary[] {
  return s.sections.map((sec) => {
    const c = { answered: 0, notAnswered: 0, notVisited: 0, marked: 0, answeredMarked: 0 };
    for (const id of sec.questionIds) c[s.q[id].status]++;
    return { code: sec.code, name: sec.name, total: sec.questionIds.length, ...c };
  });
}

/** Saved answers that count for scoring. Answered-and-marked counts only when the rules say so. */
export function scoredResponses(s: AttemptState, markedAnsweredEvaluated: (questionId: string) => boolean): Map<string, Response | null> {
  const out = new Map<string, Response | null>();
  for (const [id, st] of Object.entries(s.q)) {
    const counts = st.status === "answered" || (st.status === "answeredMarked" && markedAnsweredEvaluated(id));
    out.set(id, counts ? st.saved : null);
  }
  return out;
}
