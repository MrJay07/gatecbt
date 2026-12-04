/**
 * Expert review: what a reviewer can decide about a question, the file that carries those decisions out of
 * the browser, and how they are applied to the data (scripts/apply-review.ts). The app is static, so the
 * browser never writes the bank itself; a maintainer applies an exported file and commits the result.
 */
import { z } from "zod";
import { type Paper, QuestionId, type SolutionFile } from "./schema";

export const REVIEW_FORMAT = "gate-mn-cbt.review";

export const ReviewDecision = z
  .object({
    questionId: QuestionId,
    /** The topic the question belongs to (confirming the current tag or choosing another). */
    tag: z.object({ section: z.string().min(1), area: z.string().min(1) }).optional(),
    /** The worked solution: correct as written, or needing a correction (described in the note). */
    solution: z.enum(["expert-reviewed", "needs-correction"]).optional(),
    /** The extracted text version: matches the printed question, or needs a correction. */
    text: z.enum(["human-verified", "needs-correction"]).optional(),
    note: z.string().max(2000).optional(),
    at: z.number(),
  })
  .refine((d) => d.tag || d.solution || d.text || d.note, "a decision must record something");
export type ReviewDecision = z.infer<typeof ReviewDecision>;

export const ReviewFile = z.object({
  format: z.literal(REVIEW_FORMAT),
  version: z.literal(1),
  exportedAt: z.string(),
  reviewer: z.string().min(1).max(80),
  decisions: z.array(ReviewDecision),
});
export type ReviewFile = z.infer<typeof ReviewFile>;

export function buildReviewFile(reviewer: string, decisions: readonly ReviewDecision[], now: Date): string {
  const file: ReviewFile = { format: REVIEW_FORMAT, version: 1, exportedAt: now.toISOString(), reviewer: reviewer.trim() || "unnamed reviewer", decisions: [...decisions] };
  return JSON.stringify(file, null, 1);
}

export interface ReviewLogEntry {
  questionId: string;
  reviewer: string;
  decidedAt: string;
  appliedAt: string;
  tag?: { section: string; area: string; previous: { section: string; area: string } };
  solution?: ReviewDecision["solution"];
  text?: ReviewDecision["text"];
  note?: string;
}

export interface ApplyResult {
  papers: Record<string, Paper>;
  solutions: Record<string, SolutionFile>;
  log: ReviewLogEntry[];
  errors: string[];
  changed: { tags: number; solutions: number; texts: number };
}

/**
 * Apply a reviewer's decisions to copies of the papers and solution files.
 * - tag: the question's tag becomes the chosen topic, status "reviewed", confidence "high";
 * - solution "expert-reviewed": the worked solution's status becomes "expert-reviewed";
 * - text "human-verified": the text version's status becomes "human-verified";
 * - "needs-correction" and notes change no data; they are recorded in the log for the maintainer.
 * Any decision that cannot be applied is reported in `errors` and nothing of it is applied.
 */
export function applyReview(
  file: ReviewFile,
  papers: Record<string, Paper>,
  solutions: Record<string, SolutionFile>,
  topics: { areas: ReadonlyMap<string, string>; buckets: ReadonlySet<string> },
  now: Date,
): ApplyResult {
  const out: ApplyResult = { papers: structuredClone(papers), solutions: structuredClone(solutions), log: [], errors: [], changed: { tags: 0, solutions: 0, texts: 0 } };
  for (const d of file.decisions) {
    const year = d.questionId.slice(2, 6);
    const q = out.papers[year]?.questions.find((x) => x.id === d.questionId);
    if (!q) {
      out.errors.push(`${d.questionId}: not in the bank`);
      continue;
    }
    const sol = out.solutions[year]?.solutions.find((s) => s.questionId === d.questionId);
    const problems: string[] = [];
    if (d.tag) {
      const isBucket = topics.buckets.has(d.tag.section);
      if (!isBucket && topics.areas.get(d.tag.area) !== d.tag.section) problems.push(`topic "${d.tag.area}" is not in syllabus section ${d.tag.section}`);
      if (q.section === "GA" && d.tag.section !== "GA") problems.push("a General Aptitude question keeps the GA topic");
    }
    if (d.solution === "expert-reviewed" && !sol) problems.push("there is no worked solution to mark as reviewed");
    if (d.text === "human-verified" && !q.text) problems.push("there is no text version to verify");
    if (problems.length) {
      out.errors.push(`${d.questionId}: ${problems.join("; ")}`);
      continue;
    }
    const entry: ReviewLogEntry = { questionId: d.questionId, reviewer: file.reviewer, decidedAt: new Date(d.at).toISOString(), appliedAt: now.toISOString() };
    if (d.tag) {
      const prev = q.tags[0];
      entry.tag = { ...d.tag, previous: { section: prev.section, area: prev.area } };
      q.tags = [{ section: d.tag.section, area: d.tag.area, confidence: "high", status: "reviewed" }];
      out.changed.tags++;
    }
    if (d.solution) {
      entry.solution = d.solution;
      if (d.solution === "expert-reviewed" && sol) {
        sol.status = "expert-reviewed";
        out.changed.solutions++;
      }
    }
    if (d.text) {
      entry.text = d.text;
      if (d.text === "human-verified" && q.text) {
        q.text.status = "human-verified";
        out.changed.texts++;
      }
    }
    if (d.note) entry.note = d.note;
    out.log.push(entry);
  }
  return out;
}
