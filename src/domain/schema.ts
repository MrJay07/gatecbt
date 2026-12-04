/**
 * Data schemas shared by the importer checks, the validator script and the app.
 * One definition of what a valid rule set, question, key, image or solution is.
 */
import { z } from "zod";

export const SectionCode = z.enum(["GA", "MN"]);
export type SectionCode = z.infer<typeof SectionCode>;

export const QuestionType = z.enum(["MCQ", "MSQ", "NAT"]);
export type QuestionType = z.infer<typeof QuestionType>;

export const OptionLetter = z.enum(["A", "B", "C", "D"]);
export type OptionLetter = z.infer<typeof OptionLetter>;

export const Marks = z.union([z.literal(1), z.literal(2)]);
export type Marks = z.infer<typeof Marks>;

/** "MN2026-MN-Q17": exam year, section, and the paper's own question number. */
export const QuestionId = z.string().regex(/^MN(19|20)\d{2}-(GA|MN)-Q\d{1,3}$/);
export type QuestionId = z.infer<typeof QuestionId>;

export const VerificationStatus = z.enum([
  "unverified",
  "agent-extracted",
  "machine-checked",
  "human-verified",
]);
export type VerificationStatus = z.infer<typeof VerificationStatus>;

/** Where a fact came from. Every exam rule carries one of these. */
export const RuleSource = z.object({
  kind: z.enum(["paper", "reference-mock", "brochure", "derived", "fallback"]),
  ref: z.string().nullable(),
  quote: z.string().nullable(),
  status: VerificationStatus,
});
export type RuleSource = z.infer<typeof RuleSource>;

/** A penalty as written in the source: "1/3", "0.25", "0.33", "0". */
export const PenaltyText = z.string().regex(/^(0|\d+\/\d+|\d*\.\d+|\d+)$/);

export const RuleSet = z.object({
  id: z.string(),
  year: z.number().int(),
  label: z.string(),
  sourcePaper: z.string(),
  status: z.enum(["paper-stated", "partial", "unstated", "reference", "brochure-confirmed"]),
  durationMinutes: z.object({ value: z.number().positive().nullable(), source: RuleSource.nullable() }),
  totals: z.object({ questions: z.number().int().positive(), marks: z.number().positive(), source: RuleSource.nullable() }),
  sections: z
    .array(
      z.object({
        code: SectionCode,
        name: z.string(),
        paperQnos: z.tuple([z.number().int(), z.number().int()]),
        count: z.number().int().positive(),
        pattern: z.record(z.string(), z.number().int()).optional(),
      }),
    )
    .min(1),
  marking: z.object({
    MCQ: z.object({
      negative: z.object({ "1": PenaltyText, "2": PenaltyText }).nullable(),
      source: RuleSource.nullable(),
    }),
    MSQ: z.object({ negative: PenaltyText.nullable(), partialCredit: z.boolean().nullable(), source: RuleSource.nullable() }),
    NAT: z.object({ negative: PenaltyText.nullable(), source: RuleSource.nullable() }),
    noNegative: z.object({ questions: z.array(QuestionId), source: RuleSource.nullable() }),
  }),
  linked: z.object({
    groups: z.array(z.array(QuestionId).min(2)),
    secondNotEvaluatedIfFirstWrongOrUnattempted: z.boolean().nullable(),
    source: RuleSource.nullable(),
  }),
  commonData: z.object({ groups: z.array(z.array(QuestionId).min(2)) }),
  markedAnsweredEvaluated: z.object({ value: z.boolean().nullable(), source: RuleSource.nullable() }),
  submitLockedUntilEnd: z.object({ value: z.boolean().nullable(), source: RuleSource.nullable() }),
  notes: z.array(z.string()),
  /** Official documents cited by this rule set (e.g. the year's GATE information brochure). */
  references: z
    .array(z.object({ title: z.string(), url: z.string(), archivedUrl: z.string().nullable(), accessed: z.string() }))
    .optional(),
});
export type RuleSet = z.infer<typeof RuleSet>;

/** An exact crop from a source PDF. */
export const Img = z.object({
  src: z.string(),
  sourcePdf: z.string(),
  page: z.number().int().positive(),
  bbox: z.tuple([z.number(), z.number(), z.number(), z.number()]),
  dpi: z.number().int().positive(),
  sha256: z.string().regex(/^[0-9a-f]{64}$/),
  width: z.number().int().positive().optional(),
  height: z.number().int().positive().optional(),
  /** "webp-lossless" for born-digital pages; "webp-q92" where the source page is itself a compressed raster/scan. */
  encoding: z.string().optional(),
  /** Areas painted white in the snapshot (only the paper's own "Q.n" label), recorded for transparency. */
  masked: z.array(z.object({ bbox: z.tuple([z.number(), z.number(), z.number(), z.number()]), reason: z.string() })).optional(),
});
export type Img = z.infer<typeof Img>;

export const NumRange = z.object({ lo: z.number(), hi: z.number() }).refine((r) => r.lo <= r.hi, "lo must be <= hi");

/** The official answer key entry, preserved as published. */
export const Key = z.discriminatedUnion("kind", [
  z.object({ kind: z.literal("option"), value: OptionLetter }),
  z.object({ kind: z.literal("options"), values: z.array(OptionLetter).min(1) }),
  z.object({ kind: z.literal("range"), alternatives: z.array(NumRange).min(1) }),
  z.object({ kind: z.literal("mta"), raw: z.string() }),
  z.object({ kind: z.literal("missing"), note: z.string() }),
  z.object({ kind: z.literal("mismatch"), raw: z.string(), note: z.string() }),
]);
export type Key = z.infer<typeof Key>;

export const Tag = z.object({
  section: z.string(), // "1".."6", "GA" or "OUT"
  area: z.string(),
  confidence: z.enum(["high", "medium", "low"]),
  status: z.enum(["auto", "reviewed"]),
});
export type Tag = z.infer<typeof Tag>;

export const Question = z.object({
  id: QuestionId,
  year: z.number().int(),
  section: SectionCode,
  paperQno: z.number().int().positive(),
  type: QuestionType,
  marks: Marks,
  optionsCount: z.number().int().min(0).max(6).default(4),
  group: z
    .object({ kind: z.enum(["linked", "common-data"]), id: z.string(), position: z.number().int().min(1) })
    .nullable()
    .default(null),
  snapshot: z.array(Img).default([]),
  figures: z.array(Img).default([]),
  text: z
    .object({
      stem: z.string(),
      options: z.record(OptionLetter, z.string()).nullable(),
      status: VerificationStatus,
      method: z.enum(["text-layer", "image-transcription", "manual"]),
    })
    .nullable()
    .default(null),
  key: Key,
  keySource: z.object({ file: z.string(), page: z.number().int().positive().nullable(), method: z.enum(["image-read", "text-layer", "in-paper-marking"]), status: VerificationStatus }),
  tags: z.array(Tag).min(1),
  flags: z.array(z.string()).default([]),
  stemStart: z.string().optional(),
});
export type Question = z.infer<typeof Question>;

export const Paper = z.object({
  year: z.number().int(),
  code: z.literal("MN"),
  ruleSetId: z.string(),
  questions: z.array(Question).min(1),
});
export type Paper = z.infer<typeof Paper>;

const NumberAnswer = z.object({ kind: z.literal("number"), value: z.number(), display: z.string(), reading: z.string().optional() });
export const SolutionAnswer = z.discriminatedUnion("kind", [
  z.object({ kind: z.literal("option"), value: OptionLetter }),
  z.object({ kind: z.literal("options"), values: z.array(OptionLetter).min(1) }),
  NumberAnswer,
  z.object({
    kind: z.literal("alternatives"),
    items: z.array(z.union([NumberAnswer, z.object({ kind: z.literal("option"), value: OptionLetter, reading: z.string().optional() })])).min(2),
  }),
]);

export const Solution = z.object({
  questionId: QuestionId,
  year: z.number().int(),
  paperQno: z.number().int().positive(),
  section: SectionCode,
  type: QuestionType,
  marks: Marks,
  syllabus: z.object({ section: z.string(), area: z.string() }),
  concept: z.string().min(1),
  steps: z.string().min(1),
  optionAnalysis: z.record(OptionLetter, z.string()).nullable(),
  answer: SolutionAnswer,
  commonMistakes: z.array(z.string()),
  concepts: z.array(z.string()),
  officialKey: z.string(),
  keyCheck: z.enum(["agrees", "disagrees", "ambiguous-key-accepts-both", "mta", "key-missing"]),
  keyNote: z.string().nullable(),
  verification: z.object({
    numericScript: z.boolean(),
    script: z.string().nullable().optional(),
    secondPass: z.enum(["agrees", "differs"]).nullable(),
    keySeenBeforeSolving: z.boolean().optional(),
  }),
  author: z.literal("AI-prepared"),
  status: z.enum(["draft", "expert-reviewed"]),
});
export type Solution = z.infer<typeof Solution>;

export const SolutionFile = z.object({
  year: z.number().int(),
  paper: z.literal("MN"),
  label: z.string(),
  solutions: z.array(Solution),
});
export type SolutionFile = z.infer<typeof SolutionFile>;
