/**
 * Export and import of finished attempts as a JSON file (results move between browsers or devices this way;
 * nothing is uploaded anywhere). Every imported attempt is checked against this schema before it is stored.
 */
import { z } from "zod";
import { OptionLetter, QuestionId, QuestionType, SectionCode } from "@/domain/schema";
import type { AttemptRecord } from "./attemptStore";

export const EXPORT_FORMAT = "gate-mn-cbt.results";

const ResponseSchema = z.discriminatedUnion("kind", [
  z.object({ kind: z.literal("option"), value: OptionLetter }),
  z.object({ kind: z.literal("options"), values: z.array(OptionLetter) }),
  z.object({ kind: z.literal("nat"), text: z.string().max(40) }),
]);

const SectionSchema = z.object({ code: SectionCode, name: z.string().max(80), questionIds: z.array(QuestionId).min(1) });

const TestSchema = z.object({
  id: z.string().max(80),
  mode: z.enum(["year", "topic", "year-topic", "pattern"]),
  title: z.string().max(200),
  sections: z.array(SectionSchema).min(1),
  durationMinutes: z.number().positive(),
  durationBasis: z.enum(["year-rule", "reference-fallback", "pro-rata", "custom"]),
  scoring: z.enum(["own-year", "reference-2027"]),
  submitLocked: z.boolean(),
  complete: z.boolean(),
  warnings: z.array(z.string()),
  seed: z.number().optional(),
  filters: z.object({ years: z.array(z.number().int()), areas: z.array(z.string()), includeOutOfSyllabus: z.boolean() }).optional(),
});

const QStateSchema = z.object({
  status: z.enum(["notVisited", "notAnswered", "answered", "marked", "answeredMarked"]),
  saved: ResponseSchema.nullable(),
  timeMs: z.number().nonnegative(),
  visits: z.number().int().nonnegative(),
});

const StateSchema = z.object({
  version: z.literal(1),
  id: z.string(),
  testId: z.string(),
  sections: z.array(SectionSchema).min(1),
  types: z.record(z.string(), QuestionType),
  phase: z.enum(["not-started", "in-progress", "submitted"]),
  durationMs: z.number().positive(),
  startedAt: z.number().nullable(),
  deadline: z.number().nullable(),
  submitLocked: z.boolean(),
  cursor: z.object({ section: z.number().int().nonnegative(), index: z.number().int().nonnegative() }),
  sectionCursor: z.array(z.number().int().nonnegative()),
  draft: ResponseSchema.nullable(),
  q: z.record(z.string(), QStateSchema),
  lastTickAt: z.number().nullable(),
  submittedAt: z.number().nullable(),
  submitReason: z.enum(["user", "time-up"]).nullable(),
  nav: z.object({
    clearResponseRemovesSaved: z.boolean(),
    previousSaves: z.boolean(),
    afterLastQuestion: z.enum(["first-question", "stay"]),
    keepDraftOnTimeUp: z.boolean(),
  }),
});

export const AttemptRecordSchema = z
  .object({
    version: z.literal(1),
    // the id becomes part of a storage key, so only plain characters are accepted
    id: z.string().regex(/^[a-z0-9-]{1,40}$/),
    createdAt: z.number(),
    candidateName: z.string().max(40),
    years: z.array(z.number().int().min(2007).max(2100)).min(1),
    test: TestSchema,
    uiPhase: z.enum(["login", "instructions-1", "instructions-2", "exam", "summary", "confirm", "completed"]),
    state: StateSchema,
  })
  .refine((r) => r.state.id === r.id, "state.id must equal the attempt id")
  .refine((r) => r.test.sections.every((s) => s.questionIds.every((id) => r.state.q[id] && r.state.types[id])), "every question needs a state and a type");

export interface ExportFile {
  format: typeof EXPORT_FORMAT;
  version: 1;
  exportedAt: string;
  attempts: AttemptRecord[];
}

/** Only finished attempts are exported: an unfinished one carries a running deadline that would not survive the move. */
export function buildExport(records: readonly AttemptRecord[], now: Date): string {
  const file: ExportFile = { format: EXPORT_FORMAT, version: 1, exportedAt: now.toISOString(), attempts: records.filter((r) => r.state.phase === "submitted") };
  return JSON.stringify(file, null, 1);
}

export interface ImportResult {
  /** Valid, finished attempts not already on this device. */
  added: AttemptRecord[];
  alreadyPresent: number;
  /** Attempts in the file that were rejected, with the reason. */
  rejected: string[];
}

/** Parse an export file. Throws if the file is not a results export at all; individual bad attempts are rejected, not fatal. */
export function parseImport(text: string, existingIds: ReadonlySet<string>): ImportResult {
  let raw: unknown;
  try {
    raw = JSON.parse(text);
  } catch {
    throw new Error("This file is not valid JSON.");
  }
  const head = z.object({ format: z.literal(EXPORT_FORMAT), version: z.literal(1), attempts: z.array(z.unknown()) }).safeParse(raw);
  if (!head.success) throw new Error("This file is not a results export from this app.");
  const out: ImportResult = { added: [], alreadyPresent: 0, rejected: [] };
  const seen = new Set<string>();
  head.data.attempts.forEach((a, i) => {
    const parsed = AttemptRecordSchema.safeParse(a);
    if (!parsed.success) {
      out.rejected.push(`Attempt ${i + 1}: ${parsed.error.issues[0]?.message ?? "invalid"}`);
      return;
    }
    const rec: AttemptRecord = parsed.data;
    if (rec.state.phase !== "submitted") {
      out.rejected.push(`Attempt ${i + 1}: not finished`);
      return;
    }
    if (existingIds.has(rec.id) || seen.has(rec.id)) {
      out.alreadyPresent++;
      return;
    }
    seen.add(rec.id);
    out.added.push(rec);
  });
  return out;
}
