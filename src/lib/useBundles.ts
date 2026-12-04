"use client";

import { useEffect, useMemo, useState } from "react";
import { scoredResponses } from "@/domain/attempt";
import { type EffectiveRules, resolveRules } from "@/domain/rules";
import type { Question, RuleSet } from "@/domain/schema";
import { type AttemptScore, scoreAttempt } from "@/domain/scoring";
import type { ScoringBasis } from "@/domain/testBuilder";
import type { AttemptRecord } from "./attemptStore";
import { loadYears, type YearBundle } from "./bank";

export interface LoadedBank {
  questions: Map<string, Question>;
  rulesFor: (q: Question) => EffectiveRules;
  reference: RuleSet;
}

/** A question map plus the rules to score each question by: its own year's, or the GATE 2027 reference for every question. */
export function bankFrom(bundles: YearBundle[], scoring: ScoringBasis): LoadedBank {
  const reference = bundles[0].reference;
  const questions = new Map<string, Question>();
  const byYear = new Map<number, EffectiveRules>();
  for (const b of bundles) {
    for (const q of b.paper.questions) questions.set(q.id, q);
    byYear.set(b.paper.year, resolveRules(b.rules, reference));
  }
  const referenceRules = resolveRules(reference, reference);
  return {
    questions,
    reference,
    rulesFor: (q) => (scoring === "reference-2027" ? referenceRules : (byYear.get(q.year) ?? referenceRules)),
  };
}

/** Load the bundles for these years (each file once per page load). */
export function useYearBundles(years: readonly number[] | null): { bundles: YearBundle[] | null; error: string | null } {
  const [state, setState] = useState<{ key: string; bundles: YearBundle[] | null; error: string | null }>({ key: "", bundles: null, error: null });
  const key = years ? [...new Set(years)].sort((a, b) => a - b).join(",") : "";

  useEffect(() => {
    if (!key) return;
    let live = true;
    loadYears(key.split(",").map(Number))
      .then((bundles) => live && setState({ key, bundles, error: null }))
      .catch((e: unknown) => live && setState({ key, bundles: null, error: e instanceof Error ? e.message : String(e) }));
    return () => {
      live = false;
    };
  }, [key]);

  return state.key === key ? { bundles: state.bundles, error: state.error } : { bundles: null, error: null };
}

/** Load every year an attempt needs and expose a question map plus the rules to score each question by. */
export function useBundles(years: number[] | null, scoring: ScoringBasis | null): { bank: LoadedBank | null; error: string | null } {
  const { bundles, error } = useYearBundles(years);
  const bank = useMemo(() => (bundles?.length && scoring ? bankFrom(bundles, scoring) : null), [bundles, scoring]);
  return { bank, error };
}

export interface ScoredRecord {
  /** The test's questions in the order they were shown. */
  ordered: Question[];
  score: AttemptScore;
  /** Whether a saved answer counts for scoring (answered-and-marked counts only where the rules say so). */
  countsAsAnswer: (q: Question) => boolean;
}

/** Score a stored attempt against the current bank. Returns null if any of its questions is no longer in the bank. */
export function scoreRecord(rec: AttemptRecord, bank: LoadedBank): ScoredRecord | null {
  const ordered: Question[] = [];
  for (const s of rec.test.sections)
    for (const id of s.questionIds) {
      const q = bank.questions.get(id);
      if (!q) return null;
      ordered.push(q);
    }
  const countsAsAnswer = (q: Question) => rec.state.q[q.id]?.status !== "answeredMarked" || bank.rulesFor(q).markedAnsweredEvaluated;
  const responses = scoredResponses(rec.state, (qid) => countsAsAnswer(bank.questions.get(qid)!));
  return { ordered, score: scoreAttempt(ordered, responses, bank.rulesFor), countsAsAnswer };
}
