/**
 * Attempts live in this browser only (no login, nothing leaves the device).
 * Every change is written straight away, so a refresh or a closed tab resumes where it stopped.
 */
import { type AttemptState, createAttempt } from "@/domain/attempt";
import type { QuestionType } from "@/domain/schema";
import type { TestDefinition } from "@/domain/testBuilder";

/** "login" is no longer shown (tests open on the instructions); it remains only so older saved or exported attempts still load. */
export type UiPhase = "login" | "instructions-1" | "instructions-2" | "exam" | "summary" | "confirm" | "completed";

export interface AttemptRecord {
  version: 1;
  id: string;
  createdAt: number;
  candidateName: string;
  /** Years whose bundles this attempt needs (one for a year paper; several for mixed tests). */
  years: number[];
  test: TestDefinition;
  uiPhase: UiPhase;
  state: AttemptState;
}

export interface AttemptSummary {
  id: string;
  title: string;
  createdAt: number;
  phase: AttemptState["phase"];
  uiPhase: UiPhase;
}

const PREFIX = "gatemn.v1.";
const INDEX_KEY = `${PREFIX}attempts`;
const NAME_KEY = `${PREFIX}candidateName`;

function readIndex(): AttemptSummary[] {
  try {
    return JSON.parse(localStorage.getItem(INDEX_KEY) ?? "[]") as AttemptSummary[];
  } catch {
    return [];
  }
}

export function listAttempts(): AttemptSummary[] {
  return readIndex().sort((a, b) => b.createdAt - a.createdAt);
}

const CHANGE_EVENT = "gatemn-attempts-changed";

/** For useSyncExternalStore: notified when attempts change in this tab or another one. */
export function subscribeAttempts(onChange: () => void): () => void {
  window.addEventListener(CHANGE_EVENT, onChange);
  window.addEventListener("storage", onChange);
  return () => {
    window.removeEventListener(CHANGE_EVENT, onChange);
    window.removeEventListener("storage", onChange);
  };
}

/** Raw index string — stable between changes, so it is safe as a useSyncExternalStore snapshot. */
export function attemptsSnapshot(): string {
  return localStorage.getItem(INDEX_KEY) ?? "[]";
}

export function parseAttempts(raw: string): AttemptSummary[] {
  try {
    return (JSON.parse(raw) as AttemptSummary[]).sort((a, b) => b.createdAt - a.createdAt);
  } catch {
    return [];
  }
}

export function loadAttempt(id: string): AttemptRecord | null {
  try {
    const raw = localStorage.getItem(`${PREFIX}attempt.${id}`);
    if (!raw) return null;
    const rec = JSON.parse(raw) as AttemptRecord;
    // there is no sign-in screen any more: an attempt saved there opens on the instructions
    return rec.uiPhase === "login" ? { ...rec, uiPhase: "instructions-1" } : rec;
  } catch {
    return null;
  }
}

export function saveAttempt(rec: AttemptRecord): void {
  localStorage.setItem(`${PREFIX}attempt.${rec.id}`, JSON.stringify(rec));
  const summary: AttemptSummary = { id: rec.id, title: rec.test.title, createdAt: rec.createdAt, phase: rec.state.phase, uiPhase: rec.uiPhase };
  const before = localStorage.getItem(INDEX_KEY);
  const index = readIndex().filter((a) => a.id !== rec.id);
  const after = JSON.stringify([...index, summary]);
  if (after !== before) {
    localStorage.setItem(INDEX_KEY, after);
    window.dispatchEvent(new Event(CHANGE_EVENT));
  }
}

export function deleteAttempt(id: string): void {
  localStorage.removeItem(`${PREFIX}attempt.${id}`);
  localStorage.setItem(INDEX_KEY, JSON.stringify(readIndex().filter((a) => a.id !== id)));
  window.dispatchEvent(new Event(CHANGE_EVENT));
}

export function getCandidateName(): string {
  return localStorage.getItem(NAME_KEY) || "Candidate";
}

const LOCK_KEY = `${PREFIX}lockSubmit`;

/** Whether new full papers and pattern tests keep Submit locked until the time ends (off unless chosen). */
export function getLockSubmit(): boolean {
  return localStorage.getItem(LOCK_KEY) === "1";
}

export function setLockSubmit(on: boolean): void {
  if (on) localStorage.setItem(LOCK_KEY, "1");
  else localStorage.removeItem(LOCK_KEY);
}

export function setCandidateName(name: string): void {
  localStorage.setItem(NAME_KEY, name.trim().slice(0, 40) || "Candidate");
}

export function newAttemptId(): string {
  return `${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 8)}`;
}

/** Store a fresh attempt for a built test and return its id. */
export function storeNewAttempt(test: TestDefinition, types: Record<string, QuestionType>): string {
  const id = newAttemptId();
  const ids = test.sections.flatMap((s) => s.questionIds);
  const years = [...new Set(ids.map((q) => Number(q.slice(2, 6))))].sort((a, b) => a - b);
  const state = createAttempt({
    id,
    testId: test.id,
    sections: test.sections,
    types: Object.fromEntries(ids.map((q) => [q, types[q]])),
    durationMinutes: test.durationMinutes,
    submitLocked: test.submitLocked,
  });
  saveAttempt({ version: 1, id, createdAt: Date.now(), candidateName: getCandidateName(), years, test, uiPhase: "instructions-1", state });
  return id;
}

/** Every stored attempt that can still be read, newest first. */
export function loadAllAttempts(): AttemptRecord[] {
  return listAttempts()
    .map((a) => loadAttempt(a.id))
    .filter((r): r is AttemptRecord => r !== null);
}
