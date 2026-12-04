"use client";

import { useMemo, useState } from "react";
import type { QuestionType } from "@/domain/schema";
import { buildCustomTest, buildPatternTest, customTestPool, formatYearList, type ScoringBasis, type TestDefinition } from "@/domain/testBuilder";
import type { BankIndex, CatalogEntry } from "@/lib/bank";

type Mode = "topic" | "year-topic" | "pattern";

const MODES: { id: Mode; label: string; hint: string }[] = [
  { id: "topic", label: "Topic test", hint: "Questions on the topics you choose, from a range of years." },
  { id: "year-topic", label: "Year + topic", hint: "Questions on the topics you choose, from the years you pick." },
  { id: "pattern", label: "Full pattern test", hint: "A 65-question paper in the GATE 2027 pattern, drawn from all years." },
];

function randomSeed(): number {
  return crypto.getRandomValues(new Uint32Array(1))[0];
}

const penaltyText = (t: string) => (t === "0" ? "no negative marks" : `−${t}`);

export function PracticeSetup({
  index,
  allowEarlySubmit,
  busy,
  onStart,
}: {
  index: BankIndex;
  allowEarlySubmit: boolean;
  busy: boolean;
  onStart: (test: TestDefinition, types: Record<string, QuestionType>) => void;
}) {
  const catalog = index.catalog;
  const allYears = useMemo(() => index.years.filter((y) => y.available).map((y) => y.year), [index]);
  const fallbackYears = useMemo(() => index.years.filter((y) => y.rules === "unstated" || y.rules === "partial").map((y) => y.year), [index]);
  const types = useMemo(() => Object.fromEntries(catalog.map((q) => [q.id, q.type])), [catalog]);
  const marksOf = useMemo(() => new Map(catalog.map((q) => [q.id, q.marks])), [catalog]);

  const [mode, setMode] = useState<Mode>("topic");
  const [areas, setAreas] = useState<Set<string>>(() => new Set());
  const [yearFrom, setYearFrom] = useState(allYears[0] ?? 2007);
  const [yearTo, setYearTo] = useState(allYears[allYears.length - 1] ?? 2026);
  const [years, setYears] = useState<Set<number>>(() => new Set());
  const [count, setCount] = useState(20);
  const [scoring, setScoring] = useState<ScoringBasis>("own-year");
  const [customMinutes, setCustomMinutes] = useState("");
  const [seed, setSeed] = useState(randomSeed);

  const yearFilter = useMemo(
    () => (mode === "topic" ? allYears.filter((y) => y >= Math.min(yearFrom, yearTo) && y <= Math.max(yearFrom, yearTo)) : [...years].sort((a, b) => a - b)),
    [mode, allYears, yearFrom, yearTo, years],
  );

  // questions available per topic under the current year filter (whole Common Data / Linked sets count once per member)
  const available = useMemo(() => {
    const size = (pool: CatalogEntry[][]) => pool.reduce((n, u) => n + u.length, 0);
    const per = new Map<string, number>();
    const buckets = [...index.syllabus.sections.flatMap((s) => s.areas.map((a) => a.name)), "GA", "OUT"];
    for (const b of buckets) per.set(b, size(customTestPool(catalog, { years: yearFilter, areas: [b] })));
    const chosen = size(customTestPool(catalog, { years: yearFilter, areas: [...areas] }));
    return { per, chosen };
  }, [catalog, index.syllabus, yearFilter, areas]);

  const minutes = Number(customMinutes);
  const durationOverride = customMinutes.trim() !== "" && Number.isFinite(minutes) && minutes >= 1 && minutes <= 600 ? Math.round(minutes) : undefined;
  const ready = mode === "pattern" || (areas.size > 0 && yearFilter.length > 0 && available.chosen > 0 && count >= 1);

  const preview = useMemo<TestDefinition | null>(() => {
    if (!ready) return null;
    if (mode === "pattern") return buildPatternTest(catalog, index.reference, seed, { allowEarlySubmit });
    return buildCustomTest(catalog, {
      mode,
      years: yearFilter,
      areas: [...areas],
      count: Math.min(count, available.chosen),
      seed,
      scoring,
      durationMinutes: durationOverride,
      includeOutOfSyllabus: areas.has("OUT"),
      yearsWithFallbackRules: fallbackYears,
    });
  }, [ready, mode, catalog, index.reference, seed, allowEarlySubmit, yearFilter, areas, count, available.chosen, scoring, durationOverride, fallbackYears]);

  const previewIds = preview ? preview.sections.flatMap((s) => s.questionIds) : [];
  const previewMarks = previewIds.reduce((t, id) => t + (marksOf.get(id) ?? 0), 0);

  const toggleArea = (name: string, on: boolean) =>
    setAreas((prev) => {
      const next = new Set(prev);
      if (on) next.add(name);
      else next.delete(name);
      return next;
    });
  const setMany = (names: string[], on: boolean) =>
    setAreas((prev) => {
      const next = new Set(prev);
      for (const n of names) {
        if (on) next.add(n);
        else next.delete(n);
      }
      return next;
    });

  const ref = index.reference;
  const refMcq = ref.marking.MCQ.negative;

  return (
    <section className="mt-6 rounded border border-gray-200">
      <div className="flex flex-wrap gap-1 border-b border-gray-200 bg-gray-50 px-2 pt-2" role="tablist" aria-label="Kind of practice test">
        {MODES.map((m) => (
          <button
            key={m.id}
            type="button"
            role="tab"
            aria-selected={mode === m.id}
            className={`rounded-t border px-3 py-1.5 font-semibold ${mode === m.id ? "-mb-px border-gray-200 border-b-white bg-white text-[#8c1d18]" : "border-transparent text-gray-600 hover:text-gray-900"}`}
            onClick={() => setMode(m.id)}
          >
            {m.label}
          </button>
        ))}
      </div>
      <div className="p-4">
        <p className="text-gray-600">{MODES.find((m) => m.id === mode)!.hint} Practice tests are custom selections, not official papers.</p>

        {mode === "pattern" ? (
          <div className="mt-3 space-y-2">
            <p>
              <b>65 questions, 100 marks, {ref.durationMinutes.value ?? 180} minutes</b>, in the section pattern of the GATE 2027 mock:
            </p>
            <ul className="ml-5 list-disc">
              {ref.sections.map((s) => (
                <li key={s.code}>
                  {s.name}: {Object.entries(s.pattern ?? {})
                    .map(([m, n]) => `${n} × ${m}-mark`)
                    .join(" + ")}
                </li>
              ))}
            </ul>
            <p>
              Marking follows GATE 2027 for every question: a wrong MCQ answer costs {refMcq ? `${refMcq["1"]} (1-mark) and ${refMcq["2"]} (2-mark)` : "the reference penalty"}; MSQ:{" "}
              {penaltyText(ref.marking.MSQ.negative ?? "0")}; NAT: {penaltyText(ref.marking.NAT.negative ?? "0")}.
            </p>
            <p className="text-[13px] text-gray-600">
              Questions are drawn at random from all {allYears.length} papers. Left out: questions without a usable official key or marked &quot;marks to all&quot;, Linked Answer pairs (the
              2027 pattern has none), and questions outside the 2027 syllabus. Question types are those of the source questions, so the MCQ / MSQ / NAT mix differs from a real 2027
              paper. Submit stays locked until the time ends{allowEarlySubmit ? ", unless early submit is allowed above (it is)" : " (see the early-submit setting above)"}.
            </p>
          </div>
        ) : (
          <>
            <fieldset className="mt-3">
              <legend className="font-semibold">Years</legend>
              {mode === "topic" ? (
                <div className="mt-1 flex flex-wrap items-center gap-2">
                  <label>
                    From{" "}
                    <select className="rounded border border-gray-300 px-1 py-0.5" value={yearFrom} onChange={(e) => setYearFrom(Number(e.target.value))}>
                      {allYears.map((y) => (
                        <option key={y}>{y}</option>
                      ))}
                    </select>
                  </label>
                  <label>
                    to{" "}
                    <select className="rounded border border-gray-300 px-1 py-0.5" value={yearTo} onChange={(e) => setYearTo(Number(e.target.value))}>
                      {allYears.map((y) => (
                        <option key={y}>{y}</option>
                      ))}
                    </select>
                  </label>
                  <span className="text-gray-500">({yearFilter.length} papers)</span>
                </div>
              ) : (
                <div className="mt-1">
                  <div className="flex flex-wrap gap-x-3 gap-y-1">
                    {allYears.map((y) => (
                      <label key={y} className="flex items-center gap-1">
                        <input
                          type="checkbox"
                          checked={years.has(y)}
                          onChange={(e) =>
                            setYears((prev) => {
                              const next = new Set(prev);
                              if (e.target.checked) next.add(y);
                              else next.delete(y);
                              return next;
                            })
                          }
                        />
                        {y}
                      </label>
                    ))}
                  </div>
                  <div className="mt-1 flex gap-3 text-[13px]">
                    <button type="button" className="text-[#147eb3] hover:underline" onClick={() => setYears(new Set(allYears))}>
                      Select all years
                    </button>
                    <button type="button" className="text-[#147eb3] hover:underline" onClick={() => setYears(new Set())}>
                      Clear
                    </button>
                  </div>
                </div>
              )}
            </fieldset>

            <fieldset className="mt-4">
              <legend className="font-semibold">Topics (GATE 2027 MN syllabus)</legend>
              <p className="text-[12px] text-gray-500">
                The number after each topic is how many questions are available for the years chosen. Topic tags were assigned automatically and have not yet been reviewed.
              </p>
              <div className="mt-2 grid gap-3 sm:grid-cols-2">
                {index.syllabus.sections.map((sec) => {
                  const names = sec.areas.map((a) => a.name);
                  const on = names.filter((n) => areas.has(n)).length;
                  return (
                    <div key={sec.id} className="rounded border border-gray-100 p-2">
                      <label className="flex items-start gap-2 font-semibold">
                        <input
                          type="checkbox"
                          className="mt-1"
                          checked={on === names.length}
                          ref={(el) => {
                            if (el) el.indeterminate = on > 0 && on < names.length;
                          }}
                          onChange={(e) => setMany(names, e.target.checked)}
                        />
                        <span>
                          {sec.id}. {sec.name}
                        </span>
                      </label>
                      <div className="ml-6 mt-1 space-y-0.5">
                        {sec.areas.map((a) => (
                          <label key={a.id} className="flex items-center gap-2">
                            <input type="checkbox" checked={areas.has(a.name)} onChange={(e) => toggleArea(a.name, e.target.checked)} />
                            <span>
                              {a.name} <span className="text-gray-500">({available.per.get(a.name) ?? 0})</span>
                            </span>
                          </label>
                        ))}
                      </div>
                    </div>
                  );
                })}
                <div className="rounded border border-gray-100 p-2">
                  {index.syllabus.extraBuckets.map((b) => (
                    <label key={b.id} className="flex items-start gap-2" title={b.note}>
                      <input type="checkbox" className="mt-1" checked={areas.has(b.id)} onChange={(e) => toggleArea(b.id, e.target.checked)} />
                      <span>
                        <span className="font-semibold">{b.name}</span> <span className="text-gray-500">({available.per.get(b.id) ?? 0})</span>
                        {b.id === "OUT" ? <span className="block text-[12px] text-gray-500">Older questions whose topic is not in the 2027 syllabus.</span> : null}
                      </span>
                    </label>
                  ))}
                </div>
              </div>
              <div className="mt-2 flex gap-3 text-[13px]">
                <button
                  type="button"
                  className="text-[#147eb3] hover:underline"
                  onClick={() => setAreas(new Set([...index.syllabus.sections.flatMap((s) => s.areas.map((a) => a.name)), "GA"]))}
                >
                  Select every syllabus topic
                </button>
                <button type="button" className="text-[#147eb3] hover:underline" onClick={() => setAreas(new Set())}>
                  Clear
                </button>
              </div>
            </fieldset>

            <div className="mt-4 flex flex-wrap items-end gap-x-6 gap-y-3">
              <label className="flex flex-col">
                <span className="font-semibold">Number of questions</span>
                <input
                  type="number"
                  min={1}
                  max={Math.max(1, available.chosen)}
                  className="w-28 rounded border border-gray-300 px-2 py-1"
                  value={count}
                  onChange={(e) => setCount(Math.max(1, Math.min(200, Math.round(Number(e.target.value) || 1))))}
                />
              </label>
              <span className="pb-1 text-gray-600">
                {areas.size === 0
                  ? "Choose at least one topic."
                  : yearFilter.length === 0
                    ? "Choose at least one year."
                    : `${available.chosen} question${available.chosen === 1 ? "" : "s"} match${available.chosen === 1 ? "es" : ""}${count > available.chosen ? `; the test will use all ${available.chosen}` : ""}.`}
              </span>
            </div>

            <fieldset className="mt-4">
              <legend className="font-semibold">Marking</legend>
              <label className="mt-1 flex items-start gap-2">
                <input type="radio" className="mt-1" name="scoring" checked={scoring === "own-year"} onChange={() => setScoring("own-year")} />
                <span>
                  Each question by its own year&apos;s rules <span className="text-gray-500">(for example 0.25 / 0.5 for a wrong MCQ in 2007–2008, ⅓ / ⅔ later)</span>
                </span>
              </label>
              <label className="mt-1 flex items-start gap-2">
                <input type="radio" className="mt-1" name="scoring" checked={scoring === "reference-2027"} onChange={() => setScoring("reference-2027")} />
                <span>Every question by GATE 2027 marking</span>
              </label>
            </fieldset>

            <div className="mt-4">
              <span className="font-semibold">Duration</span>
              <div className="mt-1 flex flex-wrap items-center gap-2">
                <input
                  type="number"
                  min={1}
                  max={600}
                  placeholder={preview && !durationOverride ? String(preview.durationMinutes) : ""}
                  className="w-28 rounded border border-gray-300 px-2 py-1"
                  aria-label="Duration in minutes (leave empty for the pro-rata default)"
                  value={customMinutes}
                  onChange={(e) => setCustomMinutes(e.target.value)}
                />
                <span>minutes</span>
              </div>
              <p className="mt-1 text-[13px] text-gray-600">
                {durationOverride
                  ? "Your own choice. Clear the box to go back to the default."
                  : "Leave empty for the default: 180 min × marks ÷ 100, the full-paper rate. This is a custom rule; there is no official one for practice tests."}
              </p>
            </div>
            <p className="mt-3 text-[13px] text-gray-600">
              You can submit a practice test at any time. Common Data and Linked Answer sets always come whole; questions without a usable official key or marked &quot;marks
              to all&quot; are left out.
            </p>
          </>
        )}

        <div className="mt-4 flex flex-wrap items-center gap-4 border-t border-gray-100 pt-3">
          <button
            type="button"
            className="rounded bg-[#147eb3] px-4 py-1.5 font-semibold text-white disabled:opacity-50"
            disabled={!preview || previewIds.length === 0 || busy}
            onClick={() => {
              if (!preview) return;
              onStart(preview, types);
              setSeed(randomSeed());
            }}
          >
            {busy ? "Preparing…" : "Start test"}
          </button>
          {preview && previewIds.length ? (
            <span className="text-gray-700">
              {previewIds.length} questions · {previewMarks} marks · {preview.durationMinutes} min
              {mode !== "pattern" ? ` · from ${formatYearList([...new Set(previewIds.map((id) => Number(id.slice(2, 6))))].sort((a, b) => a - b))}` : ""}
            </span>
          ) : null}
        </div>
        {preview?.warnings.some((w) => /^Only|only \d+ of/.test(w)) ? (
          <p className="mt-2 text-[13px] text-[#8c1d18]">{preview.warnings.filter((w) => /^Only|only \d+ of/.test(w)).join(" ")}</p>
        ) : null}
      </div>
    </section>
  );
}
