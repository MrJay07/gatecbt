/** Review decisions kept in this browser until they are exported (see src/domain/review.ts). */
import { ReviewDecision } from "@/domain/review";

const KEY = "gatemn.v1.review";
const CHANGE = "gatemn-review-changed";

interface Stored {
  reviewer: string;
  decisions: Record<string, ReviewDecision>;
}

function read(): Stored {
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) ?? "{}") as Partial<Stored>;
    const decisions: Record<string, ReviewDecision> = {};
    for (const [id, d] of Object.entries(raw.decisions ?? {})) {
      const ok = ReviewDecision.safeParse(d);
      if (ok.success) decisions[id] = ok.data;
    }
    return { reviewer: typeof raw.reviewer === "string" ? raw.reviewer : "", decisions };
  } catch {
    return { reviewer: "", decisions: {} };
  }
}

function write(s: Stored) {
  localStorage.setItem(KEY, JSON.stringify(s));
  window.dispatchEvent(new Event(CHANGE));
}

export function subscribeReview(onChange: () => void): () => void {
  window.addEventListener(CHANGE, onChange);
  window.addEventListener("storage", onChange);
  return () => {
    window.removeEventListener(CHANGE, onChange);
    window.removeEventListener("storage", onChange);
  };
}

/** Raw stored string: stable between changes, so safe as a useSyncExternalStore snapshot. */
export function reviewSnapshot(): string {
  return localStorage.getItem(KEY) ?? "{}";
}

export function parseReview(raw: string): Stored {
  void raw; // the snapshot only signals a change; read() validates what is stored
  return read();
}

export function setReviewer(name: string) {
  write({ ...read(), reviewer: name.slice(0, 80) });
}

/** Merge a change into the question's decision; a decision left empty is removed. */
export function updateDecision(questionId: string, change: Partial<Omit<ReviewDecision, "questionId" | "at">>) {
  const s = read();
  const merged = { ...s.decisions[questionId], ...change, questionId, at: Date.now() } as ReviewDecision;
  for (const k of ["tag", "solution", "text", "note"] as const) if (merged[k] === undefined || merged[k] === "") delete merged[k];
  const decisions = { ...s.decisions };
  if (merged.tag || merged.solution || merged.text || merged.note) decisions[questionId] = merged;
  else delete decisions[questionId];
  write({ ...s, decisions });
}

export function clearDecisions() {
  write({ ...read(), decisions: {} });
}
