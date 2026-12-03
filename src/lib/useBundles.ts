"use client";

import { useEffect, useMemo, useState } from "react";
import { type EffectiveRules, resolveRules } from "@/domain/rules";
import type { Question, RuleSet } from "@/domain/schema";
import type { ScoringBasis } from "@/domain/testBuilder";
import { loadYear, type YearBundle } from "./bank";

export interface LoadedBank {
  questions: Map<string, Question>;
  rulesFor: (q: Question) => EffectiveRules;
  reference: RuleSet;
}

/** Load every year an attempt needs and expose a question map plus the rules to score each question by. */
export function useBundles(years: number[] | null, scoring: ScoringBasis | null): { bank: LoadedBank | null; error: string | null } {
  const [bundles, setBundles] = useState<YearBundle[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const key = years?.join(",") ?? "";

  useEffect(() => {
    if (!key) return;
    let live = true;
    Promise.all(key.split(",").map((y) => loadYear(Number(y))))
      .then((b) => live && setBundles(b))
      .catch((e: unknown) => live && setError(e instanceof Error ? e.message : String(e)));
    return () => {
      live = false;
    };
  }, [key]);

  const bank = useMemo<LoadedBank | null>(() => {
    if (!bundles || !scoring) return null;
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
  }, [bundles, scoring]);

  return { bank, error };
}
