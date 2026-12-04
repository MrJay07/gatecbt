"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { use, useEffect, useMemo, useState } from "react";
import { browser } from "react-dom";
import { Snapshot } from "@/components/cbt/QuestionView";
import { SolutionView } from "@/components/solution/SolutionView";
import { formatKey, sourceLabel } from "@/domain/display";
import type { Question } from "@/domain/schema";
import { type BankIndex, loadIndex, loadSearch, loadSolutionMap, type PublishedSolution, searchTerms } from "@/lib/bank";
import { bankFrom, useYearBundles } from "@/lib/useBundles";

const PAGE = 15;

function keySource(q: Question): string {
  const file = q.keySource.file.split("/").pop() ?? q.keySource.file;
  const where = q.keySource.page ? `${file}, page ${q.keySource.page}` : file;
  return q.keySource.method === "in-paper-marking" ? `as marked in the official question paper (${where})` : `from the official answer key (${where})`;
}

function Card({ q, sol, solutionsReady }: { q: Question; sol: PublishedSolution | undefined; solutionsReady: boolean }) {
  const [open, setOpen] = useState(false);
  const tag = q.tags[0];
  return (
    <article className="rounded border border-gray-200">
      <header className="flex flex-wrap items-baseline justify-between gap-2 border-b border-gray-100 bg-gray-50 px-3 py-1.5 text-[13px]">
        <b>{sourceLabel(q)}</b>
        <span className="text-gray-600">
          {q.type} · {q.marks} mark{q.marks === 1 ? "" : "s"} · {tag?.area ?? "No topic"}
          {q.group ? ` · ${q.group.kind === "linked" ? "Linked Answer" : "Common Data"} set` : ""}
        </span>
      </header>
      <div className="overflow-x-auto p-3">
        <Snapshot q={q} />
      </div>
      {q.text ? (
        <details className="border-t border-gray-100 px-3 py-2 text-[13px]">
          <summary className="cursor-pointer text-gray-600">Text version (taken from the PDF; unverified — the image above is authoritative)</summary>
          <p className="mt-1 whitespace-pre-wrap text-gray-800">{q.text.stem}</p>
        </details>
      ) : null}
      <div className="border-t border-gray-100 px-3 py-2">
        <button type="button" className="font-semibold text-[#147eb3] hover:underline" aria-expanded={open} onClick={() => setOpen((o) => !o)}>
          {open ? "Hide answer and solution" : "Show answer and solution"}
        </button>
        {open ? (
          <div className="mt-2 space-y-3">
            <p className="text-[13.5px]">
              <b>Official key:</b> {formatKey(q.key)} <span className="text-gray-600">· {keySource(q)}</span>
              {q.key.kind === "missing" || q.key.kind === "mismatch" ? <span className="block text-gray-600">{q.key.note}</span> : null}
            </p>
            {sol ? (
              <SolutionView sol={sol} />
            ) : (
              <p className="text-gray-500">{solutionsReady ? "No worked solution has been written for this question yet." : "Loading the worked solution…"}</p>
            )}
          </div>
        ) : null}
      </div>
    </article>
  );
}

export default function BankBrowser() {
  use(browser("The question bank is browsed in the browser."));
  const params = useSearchParams();
  const [index, setIndex] = useState<BankIndex | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [year, setYear] = useState<string>(params.get("year") ?? "2026");
  const [topic, setTopic] = useState<string>(params.get("topic") ?? "all");
  const [shown, setShown] = useState(PAGE);
  const [query, setQuery] = useState(params.get("q") ?? "");
  const [searchIndex, setSearchIndex] = useState<Map<string, string> | null>(null);
  const terms = useMemo(() => searchTerms(query), [query]);
  const [solutions, setSolutions] = useState<Map<string, PublishedSolution> | null>(null);

  useEffect(() => {
    loadIndex()
      .then(setIndex)
      .catch((e: unknown) => setError(e instanceof Error ? e.message : String(e)));
  }, []);

  // the search index is fetched only once someone searches
  useEffect(() => {
    if (!terms.length || searchIndex) return;
    loadSearch()
      .then(setSearchIndex)
      .catch(() => setSearchIndex(new Map()));
  }, [terms.length, searchIndex]);

  const years = useMemo(() => (index ? index.years.filter((y) => y.available).map((y) => y.year).sort((a, b) => b - a) : []), [index]);
  const ready = year !== "all" || topic !== "all" || terms.length > 0;
  const matching = useMemo(() => {
    if (!index || !ready) return [];
    return index.catalog
      .filter((q) => (year === "all" || q.year === Number(year)) && (topic === "all" || q.tags[0]?.area === topic || q.tags[0]?.section === topic))
      .filter((q) => !terms.length || (searchIndex !== null && terms.every((t) => searchIndex.get(q.id)?.includes(t))))
      .sort((a, b) => b.year - a.year || (a.section === b.section ? 0 : a.section === "GA" ? -1 : 1) || a.paperQno - b.paperQno);
  }, [index, year, topic, ready, terms, searchIndex]);
  const page = matching.slice(0, shown);
  const neededYears = useMemo(() => [...new Set(page.map((q) => q.year))], [page]);
  const { bundles, error: bundleError } = useYearBundles(neededYears.length ? neededYears : null);
  const questions = useMemo(() => (bundles?.length ? bankFrom(bundles, "own-year").questions : null), [bundles]);

  const yearsKey = neededYears.join(",");
  useEffect(() => {
    if (!yearsKey) return;
    let live = true;
    loadSolutionMap(yearsKey.split(",").map(Number))
      .then((m) => live && setSolutions((prev) => new Map([...(prev ?? []), ...m])))
      .catch(() => live && setSolutions((prev) => prev ?? new Map()));
    return () => {
      live = false;
    };
  }, [yearsKey]);

  const solutionCount = index ? index.years.reduce((n, y) => n + y.solutions, 0) : 0;
  const choose = (next: { year?: string; topic?: string; q?: string }) => {
    if (next.year !== undefined) setYear(next.year);
    if (next.topic !== undefined) setTopic(next.topic);
    if (next.q !== undefined) setQuery(next.q);
    setShown(PAGE);
    const p = new URLSearchParams({ year: next.year ?? year, topic: next.topic ?? topic });
    const q = next.q ?? query;
    if (q.trim()) p.set("q", q);
    window.history.replaceState(null, "", `/bank?${p}`);
  };

  return (
    <main className="mx-auto w-full max-w-4xl px-5 py-8 text-[14px] text-gray-900">
      <Link className="text-[13px] font-semibold text-[#147eb3] hover:underline" href="/">
        ← Back to tests
      </Link>
      <h1 className="mt-3 text-xl font-bold text-[#8c1d18]">Question bank</h1>
      <p className="text-gray-600">
        Read past GATE MN questions exactly as printed, with the official key and, where written, a worked solution. No timer and nothing is scored. Answers stay hidden until
        you ask for them.
        {index ? ` Worked solutions written so far: ${solutionCount} of ${index.catalog.length} questions.` : ""}
      </p>

      <div className="mt-4 flex flex-wrap items-center gap-4 rounded border border-gray-200 bg-gray-50 px-3 py-2">
        <label className="flex items-center gap-2">
          Year
          <select className="rounded border border-gray-300 bg-white px-1 py-0.5" value={year} onChange={(e) => choose({ year: e.target.value })}>
            <option value="all">All years</option>
            {years.map((y) => (
              <option key={y} value={y}>
                {y}
              </option>
            ))}
          </select>
        </label>
        <label className="flex items-center gap-2">
          Topic
          <select className="max-w-72 rounded border border-gray-300 bg-white px-1 py-0.5" value={topic} onChange={(e) => choose({ topic: e.target.value })}>
            <option value="all">All topics</option>
            {index?.syllabus.sections.map((s) => (
              <optgroup key={s.id} label={`${s.id}. ${s.name}`}>
                {s.areas.map((a) => (
                  <option key={a.id} value={a.name}>
                    {a.name}
                  </option>
                ))}
              </optgroup>
            ))}
            {index?.syllabus.extraBuckets.map((b) => (
              <option key={b.id} value={b.id}>
                {b.name}
              </option>
            ))}
          </select>
        </label>
        <label className="flex min-w-56 flex-1 items-center gap-2">
          Search
          <input
            type="search"
            className="w-full rounded border border-gray-300 bg-white px-2 py-0.5"
            placeholder="words in the question, e.g. shuttle car"
            value={query}
            onChange={(e) => choose({ q: e.target.value })}
          />
        </label>
        {ready ? <span className="text-gray-600">{terms.length && !searchIndex ? "Searching…" : `${matching.length} questions`}</span> : null}
      </div>
      {terms.length ? (
        <p className="mt-1 text-[12px] text-gray-500">
          Search covers the text of the born-digital papers (2011–2014, 2016, 2018 and 2022–2026), taken from the PDFs. The scanned papers (2007–2010, 2015, 2017,
          2019–2021) have no text yet, so their questions are found by year and topic only.
        </p>
      ) : null}

      {error || bundleError ? <p className="mt-4 text-red-700">Could not load the question bank: {error ?? bundleError}</p> : null}
      {!index ? (
        <p className="mt-6 text-gray-500">Loading…</p>
      ) : !ready ? (
        <p className="mt-6 text-gray-600">Choose a year or a topic, or search.</p>
      ) : (
        <div className="mt-4 space-y-4">
          {!questions ? (
            <p className="text-gray-500">Loading questions…</p>
          ) : (
            page.map((c) => {
              const q = questions.get(c.id);
              return q ? <Card key={q.id} q={q} sol={solutions?.get(q.id)} solutionsReady={solutions !== null} /> : null;
            })
          )}
          {shown < matching.length ? (
            <button type="button" className="rounded border border-gray-300 px-3 py-1 font-semibold text-[#147eb3] hover:border-gray-500" onClick={() => setShown((n) => n + PAGE)}>
              Show {Math.min(PAGE, matching.length - shown)} more
            </button>
          ) : null}
        </div>
      )}
    </main>
  );
}
