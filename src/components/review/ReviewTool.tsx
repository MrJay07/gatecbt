"use client";

import Link from "next/link";
import { use, useEffect, useMemo, useState, useSyncExternalStore } from "react";
import { browser } from "react-dom";
import { Snapshot } from "@/components/cbt/QuestionView";
import { downloadText } from "@/components/result/ui";
import { SolutionView } from "@/components/solution/SolutionView";
import { formatKey, sourceLabel } from "@/domain/display";
import { buildReviewFile, type ReviewDecision } from "@/domain/review";
import type { Question } from "@/domain/schema";
import { type BankIndex, loadIndex, loadSolutions, type PublishedSolution, type Syllabus } from "@/lib/bank";
import { clearDecisions, parseReview, reviewSnapshot, setReviewer, subscribeReview, updateDecision } from "@/lib/reviewStore";
import { bankFrom, useYearBundles } from "@/lib/useBundles";

const PAGE = 10;
type Show = "all" | "tag-auto" | "tag-unsure" | "tag-vs-solution" | "solution-flagged" | "undecided";
const SHOW: { id: Show; label: string }[] = [
  { id: "all", label: "All questions" },
  { id: "tag-auto", label: "Topic not yet reviewed" },
  { id: "tag-unsure", label: "Topic tag medium or low confidence" },
  { id: "tag-vs-solution", label: "Topic differs from the worked solution's topic" },
  { id: "solution-flagged", label: "Solution not simply agreeing with the key" },
  { id: "undecided", label: "No decision from me yet" },
];

const btn = (on: boolean) =>
  `rounded border px-2 py-0.5 text-[13px] ${on ? "border-[#147eb3] bg-[#147eb3] text-white" : "border-gray-300 text-gray-800 hover:border-gray-500"}`;

function TopicSelect({ value, onChange, syllabus }: { value: string; onChange: (v: string) => void; syllabus: Syllabus }) {
  return (
    <select className="max-w-72 rounded border border-gray-300 px-1 py-0.5" value={value} onChange={(e) => onChange(e.target.value)} aria-label="Topic">
      {syllabus.sections.map((s) => (
        <optgroup key={s.id} label={`${s.id}. ${s.name}`}>
          {s.areas.map((a) => (
            <option key={a.id} value={`${s.id}|${a.name}`}>
              {a.name}
            </option>
          ))}
        </optgroup>
      ))}
      {syllabus.extraBuckets.map((b) => (
        <option key={b.id} value={`${b.id}|${b.name}`}>
          {b.name}
        </option>
      ))}
    </select>
  );
}

function Card({ q, sol, decision, syllabus }: { q: Question; sol: PublishedSolution | undefined; decision: ReviewDecision | undefined; syllabus: Syllabus }) {
  const tag = q.tags[0];
  const current = `${tag.section}|${tag.area}`;
  const [pick, setPick] = useState(decision?.tag ? `${decision.tag.section}|${decision.tag.area}` : current);
  const [note, setNote] = useState(decision?.note ?? "");
  const decided = decision?.tag ? `${decision.tag.area}` : null;
  return (
    <article className="rounded border border-gray-200">
      <header className="flex flex-wrap items-baseline justify-between gap-2 border-b border-gray-100 bg-gray-50 px-3 py-1.5 text-[13px]">
        <b>{sourceLabel(q)}</b>
        <span className="text-gray-600">
          {q.type} · {q.marks} mark{q.marks === 1 ? "" : "s"} · official key {formatKey(q.key)}
          {decision ? <span className="ml-2 rounded bg-[#e8f3e8] px-1.5 text-[#006300]">decision recorded</span> : null}
        </span>
      </header>
      <div className="overflow-x-auto p-3">
        <Snapshot q={q} />
      </div>
      <div className="space-y-3 border-t border-gray-100 px-3 py-3 text-[13px]">
        <section aria-label="Topic">
          <div>
            <b>Topic.</b> Tagged {tag.area}
            {tag.section !== "GA" && tag.section !== "OUT" ? ` (section ${tag.section})` : ""} · {tag.confidence} confidence · {tag.status === "reviewed" ? "already reviewed" : "assigned automatically"}
            {decided ? <span className="text-[#006300]"> · your decision: {decided}</span> : null}
          </div>
          <div className="mt-1 flex flex-wrap items-center gap-2">
            <TopicSelect value={pick} onChange={setPick} syllabus={syllabus} />
            <button
              type="button"
              className={btn(false)}
              onClick={() => {
                const [section, area] = pick.split("|");
                updateDecision(q.id, { tag: { section, area } });
              }}
            >
              {pick === current ? "Confirm this topic" : "Change to this topic"}
            </button>
            {decision?.tag ? (
              <button type="button" className="text-gray-500 hover:underline" onClick={() => updateDecision(q.id, { tag: undefined })}>
                Undo
              </button>
            ) : null}
          </div>
        </section>

        <section aria-label="Worked solution">
          <b>Worked solution.</b>{" "}
          {sol ? (
            <>
              Key check: {sol.keyCheck}
              {sol.status === "expert-reviewed" ? " · already expert-reviewed" : ""}
              <details className="mt-1 rounded border border-gray-200">
                <summary className="cursor-pointer px-2 py-1 text-[#147eb3]">Read the solution</summary>
                <div className="border-t border-gray-100 p-2">
                  <SolutionView sol={sol} />
                </div>
              </details>
              <div className="mt-1 flex flex-wrap gap-2">
                <button type="button" className={btn(decision?.solution === "expert-reviewed")} onClick={() => updateDecision(q.id, { solution: decision?.solution === "expert-reviewed" ? undefined : "expert-reviewed" })}>
                  Correct as written
                </button>
                <button type="button" className={btn(decision?.solution === "needs-correction")} onClick={() => updateDecision(q.id, { solution: decision?.solution === "needs-correction" ? undefined : "needs-correction" })}>
                  Needs correction (say what in the note)
                </button>
              </div>
            </>
          ) : (
            <span className="text-gray-500">none written yet.</span>
          )}
        </section>

        {q.text ? (
          <section aria-label="Text version">
            <b>Text version</b> <span className="text-gray-600">(taken from the PDF; {q.text.status})</span>
            <p className="mt-1 whitespace-pre-wrap rounded border border-gray-100 bg-gray-50 p-2">{q.text.stem}</p>
            <div className="mt-1 flex flex-wrap gap-2">
              <button type="button" className={btn(decision?.text === "human-verified")} onClick={() => updateDecision(q.id, { text: decision?.text === "human-verified" ? undefined : "human-verified" })}>
                Matches the printed question
              </button>
              <button type="button" className={btn(decision?.text === "needs-correction")} onClick={() => updateDecision(q.id, { text: decision?.text === "needs-correction" ? undefined : "needs-correction" })}>
                Needs correction
              </button>
            </div>
          </section>
        ) : null}

        <label className="block">
          <b>Note</b> <span className="text-gray-600">(what to correct, or anything else for the maintainer)</span>
          <textarea
            className="mt-1 block w-full rounded border border-gray-300 px-2 py-1"
            rows={2}
            maxLength={2000}
            value={note}
            onChange={(e) => setNote(e.target.value)}
            onBlur={() => updateDecision(q.id, { note: note.trim() || undefined })}
          />
        </label>
      </div>
    </article>
  );
}

export default function ReviewTool() {
  use(browser("Review decisions are kept in this browser until exported."));
  const raw = useSyncExternalStore(subscribeReview, reviewSnapshot, () => "{}");
  const store = useMemo(() => parseReview(raw), [raw]);
  const [index, setIndex] = useState<BankIndex | null>(null);
  const [year, setYear] = useState(2026);
  const [topic, setTopic] = useState("all");
  const [show, setShow] = useState<Show>("all");
  const [shown, setShown] = useState(PAGE);
  const [solutions, setSolutions] = useState<{ year: number; map: Map<string, PublishedSolution> } | null>(null);
  const [name, setName] = useState(store.reviewer);

  useEffect(() => {
    loadIndex()
      .then(setIndex)
      .catch(() => setIndex(null));
  }, []);
  useEffect(() => {
    let live = true;
    loadSolutions(year)
      .then((f) => live && setSolutions({ year, map: new Map((f?.solutions ?? []).map((s) => [s.questionId, s])) }))
      .catch(() => live && setSolutions({ year, map: new Map() }));
    return () => {
      live = false;
    };
  }, [year]);
  const { bundles, error } = useYearBundles([year]);
  const questions = useMemo(() => (bundles?.length ? [...bankFrom(bundles, "own-year").questions.values()] : null), [bundles]);
  const solMap = solutions?.year === year ? solutions.map : null;

  const list = useMemo(() => {
    if (!questions) return [];
    return questions.filter((q) => {
      const t = q.tags[0];
      if (topic !== "all" && t.area !== topic && t.section !== topic) return false;
      const sol = solMap?.get(q.id);
      switch (show) {
        case "tag-auto":
          return t.status === "auto";
        case "tag-unsure":
          return t.confidence !== "high";
        case "tag-vs-solution":
          return sol !== undefined && t.section !== "GA" && sol.syllabus.area !== t.area;
        case "solution-flagged":
          return sol !== undefined && sol.keyCheck !== "agrees";
        case "undecided":
          return !store.decisions[q.id];
        default:
          return true;
      }
    });
  }, [questions, topic, show, solMap, store.decisions]);

  const decisions = Object.values(store.decisions);
  const years = index ? index.years.filter((y) => y.available).map((y) => y.year).sort((a, b) => b - a) : [2026];

  return (
    <main className="mx-auto w-full max-w-4xl px-5 py-8 text-[14px] text-gray-900">
      <Link className="text-[13px] font-semibold text-[#147eb3] hover:underline" href="/">
        ← Back to tests
      </Link>
      <h1 className="mt-3 text-xl font-bold text-[#8c1d18]">Expert review</h1>
      <p className="text-gray-600">
        For a subject expert. Confirm or change each question&apos;s topic, mark worked solutions as correct or needing correction, and check the text versions. Your
        decisions stay in this browser until you export them; a maintainer applies the file with <code>npm run review:apply -- file.json</code> and commits the result.
      </p>

      <div className="mt-4 flex flex-wrap items-center gap-4 rounded border border-gray-200 bg-gray-50 px-3 py-2">
        <label className="flex items-center gap-2">
          Your name
          <input className="w-44 rounded border border-gray-300 bg-white px-2 py-0.5" value={name} maxLength={80} onChange={(e) => setName(e.target.value)} onBlur={() => setReviewer(name)} />
        </label>
        <span className="text-gray-700">
          {decisions.length} decision{decisions.length === 1 ? "" : "s"} recorded in this browser
        </span>
        <span className="ml-auto flex gap-3">
          <button
            type="button"
            className="font-semibold text-[#147eb3] hover:underline disabled:text-gray-400"
            disabled={!decisions.length}
            onClick={() => downloadText(`gate-mn-review-${new Date().toISOString().slice(0, 10)}.json`, buildReviewFile(name || store.reviewer, decisions, new Date()))}
          >
            Export decisions
          </button>
          <button
            type="button"
            className="text-gray-600 hover:underline disabled:text-gray-400"
            disabled={!decisions.length}
            onClick={() => {
              if (window.confirm(`Remove all ${decisions.length} decisions from this browser? Export them first if you need them.`)) clearDecisions();
            }}
          >
            Clear
          </button>
        </span>
      </div>

      <div className="mt-3 flex flex-wrap items-center gap-4">
        <label className="flex items-center gap-2">
          Year
          <select
            className="rounded border border-gray-300 px-1 py-0.5"
            value={year}
            onChange={(e) => {
              setYear(Number(e.target.value));
              setShown(PAGE);
            }}
          >
            {years.map((y) => (
              <option key={y}>{y}</option>
            ))}
          </select>
        </label>
        <label className="flex items-center gap-2">
          Topic
          <select className="max-w-60 rounded border border-gray-300 px-1 py-0.5" value={topic} onChange={(e) => setTopic(e.target.value)}>
            <option value="all">All topics</option>
            {index?.syllabus.sections.flatMap((s) => s.areas).map((a) => (
              <option key={a.id} value={a.name}>
                {a.name}
              </option>
            ))}
            {index?.syllabus.extraBuckets.map((b) => (
              <option key={b.id} value={b.id}>
                {b.name}
              </option>
            ))}
          </select>
        </label>
        <label className="flex items-center gap-2">
          Show
          <select className="rounded border border-gray-300 px-1 py-0.5" value={show} onChange={(e) => setShow(e.target.value as Show)}>
            {SHOW.map((s) => (
              <option key={s.id} value={s.id}>
                {s.label}
              </option>
            ))}
          </select>
        </label>
        {questions ? <span className="text-gray-600">{list.length} questions</span> : null}
      </div>

      {error ? <p className="mt-4 text-red-700">Could not load the question bank: {error}</p> : null}
      {!questions || !index ? (
        <p className="mt-6 text-gray-500">Loading…</p>
      ) : (
        <div className="mt-4 space-y-4">
          {list.slice(0, shown).map((q) => (
            <Card key={q.id} q={q} sol={solMap?.get(q.id)} decision={store.decisions[q.id]} syllabus={index.syllabus} />
          ))}
          {shown < list.length ? (
            <button type="button" className="rounded border border-gray-300 px-3 py-1 font-semibold text-[#147eb3]" onClick={() => setShown((n) => n + PAGE)}>
              Show {Math.min(PAGE, list.length - shown)} more
            </button>
          ) : null}
        </div>
      )}
    </main>
  );
}
