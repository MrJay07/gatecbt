"use client";

import Link from "next/link";
import { use, useMemo, useRef, useState, useSyncExternalStore } from "react";
import { browser } from "react-dom";
import { formatDuration, formatMarks, formatPct } from "@/domain/display";
import { Badge, downloadText } from "@/components/result/ui";
import { buildExport, parseImport } from "@/lib/attemptExport";
import { type AttemptRecord, attemptsSnapshot, deleteAttempt, loadAllAttempts, saveAttempt, subscribeAttempts } from "@/lib/attemptStore";
import { bankFrom, scoreRecord, useYearBundles } from "@/lib/useBundles";
import { TrendChart, type TrendPoint } from "./TrendChart";

type Kind = "all" | "year" | "custom" | "pattern";
const KINDS: { id: Kind; label: string }[] = [
  { id: "all", label: "All tests" },
  { id: "year", label: "Full papers" },
  { id: "custom", label: "Topic tests" },
  { id: "pattern", label: "Pattern tests" },
];
const kindOf = (r: AttemptRecord): Kind => (r.test.mode === "year" ? "year" : r.test.mode === "pattern" ? "pattern" : "custom");

interface Row {
  rec: AttemptRecord;
  marks: number;
  max: number;
  pct: number | null;
  correct: number;
  wrong: number;
  unattempted: number;
  timeUsedMs: number;
}

export default function History() {
  use(browser("Results are stored in this browser."));
  const raw = useSyncExternalStore(subscribeAttempts, attemptsSnapshot, () => "[]");
  // re-read the records whenever the index changes (this tab or another)
  const records = useMemo(() => (raw ? loadAllAttempts().filter((r) => r.state.phase === "submitted") : []), [raw]);
  const years = useMemo(() => [...new Set(records.flatMap((r) => r.years))], [records]);
  const { bundles, error } = useYearBundles(years.length ? years : null);
  const [kind, setKind] = useState<Kind>("all");
  const [message, setMessage] = useState<string | null>(null);
  const file = useRef<HTMLInputElement>(null);

  const rows = useMemo<Row[] | null>(() => {
    if (!records.length) return [];
    if (!bundles) return null;
    const banks = { "own-year": bankFrom(bundles, "own-year"), "reference-2027": bankFrom(bundles, "reference-2027") };
    return records
      .map((rec) => {
        const s = scoreRecord(rec, banks[rec.test.scoring]);
        const started = rec.state.startedAt ?? 0;
        const ended = Math.min(rec.state.submittedAt ?? started, rec.state.deadline ?? Number.POSITIVE_INFINITY);
        return s
          ? {
              rec,
              marks: s.score.total,
              max: s.score.maxMarks,
              pct: s.score.maxMarks ? s.score.total / s.score.maxMarks : null,
              correct: s.score.counts.correct,
              wrong: s.score.counts.wrong,
              unattempted: s.score.counts.unattempted,
              timeUsedMs: Math.max(0, ended - started),
            }
          : null;
      })
      .filter((r): r is Row => r !== null);
  }, [records, bundles]);

  const shown = (rows ?? []).filter((r) => kind === "all" || kindOf(r.rec) === kind);
  const points: TrendPoint[] = shown
    .filter((r) => r.pct !== null)
    .map((r) => ({
      id: r.rec.id,
      at: r.rec.state.submittedAt ?? r.rec.createdAt,
      pct: r.pct!,
      title: r.rec.test.title,
      detail: `${formatMarks(r.marks)} / ${formatMarks(r.max)} marks`,
    }))
    .sort((a, b) => a.at - b.at);

  async function onImport(f: File) {
    setMessage(null);
    try {
      const text = await f.text();
      const res = parseImport(text, new Set(loadAllAttempts().map((r) => r.id)));
      for (const r of res.added) saveAttempt(r);
      const parts = [`${res.added.length} result${res.added.length === 1 ? "" : "s"} imported`];
      if (res.alreadyPresent) parts.push(`${res.alreadyPresent} already on this device`);
      if (res.rejected.length) parts.push(`${res.rejected.length} rejected (${res.rejected.slice(0, 3).join("; ")}${res.rejected.length > 3 ? "; …" : ""})`);
      setMessage(`${parts.join(", ")}.`);
    } catch (e) {
      setMessage(e instanceof Error ? e.message : String(e));
    }
  }

  return (
    <main className="mx-auto w-full max-w-5xl px-5 py-8 text-[14px] text-gray-900">
      <Link className="text-[13px] font-semibold text-[#147eb3] hover:underline" href="/">
        ← Back to tests
      </Link>
      <h1 className="mt-3 text-xl font-bold text-[#8c1d18]">Your results</h1>
      <p className="text-gray-600">
        Finished tests stored in this browser. Scores are recalculated from the current official keys each time this page opens. Nothing is sent to a server; use Export to keep a
        copy or move results to another browser.
      </p>

      <div className="mt-4 flex flex-wrap items-center gap-2">
        {KINDS.map((k) => (
          <button
            key={k.id}
            type="button"
            aria-pressed={kind === k.id}
            className={`rounded border px-2 py-0.5 text-[13px] ${kind === k.id ? "border-[#147eb3] bg-[#147eb3] text-white" : "border-gray-300 text-gray-700 hover:border-gray-500"}`}
            onClick={() => setKind(k.id)}
          >
            {k.label}
          </button>
        ))}
        <span className="ml-auto flex flex-wrap gap-3 text-[13px]">
          <button
            type="button"
            className="font-semibold text-[#147eb3] hover:underline disabled:text-gray-400"
            disabled={!records.length}
            onClick={() => downloadText(`gate-mn-results-${new Date().toISOString().slice(0, 10)}.json`, buildExport(records, new Date()))}
          >
            Export all results
          </button>
          <button type="button" className="font-semibold text-[#147eb3] hover:underline" onClick={() => file.current?.click()}>
            Import results…
          </button>
          <input
            ref={file}
            type="file"
            accept="application/json,.json"
            className="hidden"
            onChange={(e) => {
              const f = e.target.files?.[0];
              e.target.value = "";
              if (f) void onImport(f);
            }}
          />
        </span>
      </div>
      {message ? (
        <p className="mt-2 rounded border border-gray-200 bg-gray-50 px-3 py-2 text-[13px]" role="status">
          {message}
        </p>
      ) : null}

      {error ? <p className="mt-4 text-red-700">Could not load the question bank: {error}</p> : null}
      {!records.length ? (
        <p className="mt-6 text-gray-600">No finished tests yet. Results appear here after you submit a test.</p>
      ) : rows === null ? (
        <p className="mt-6 text-gray-500">Calculating scores…</p>
      ) : (
        <>
          <section className="mt-6">
            <h2 className="text-lg font-bold">Score over time</h2>
            <p className="mb-2 text-[13px] text-gray-600">Net marks as a share of the marks available, one point per finished test{kind === "all" ? "" : ` (${KINDS.find((k) => k.id === kind)!.label.toLowerCase()})`}.</p>
            <TrendChart points={points} />
          </section>

          <section className="mt-8">
            <h2 className="mb-2 text-lg font-bold">All finished tests</h2>
            {shown.length ? (
              <div className="overflow-x-auto">
                <table className="w-full border-collapse text-[13px]">
                  <thead>
                    <tr className="bg-gray-50 text-left">
                      <th className="border-b border-gray-300 px-2 py-1">Submitted</th>
                      <th className="border-b border-gray-300 px-2 py-1">Test</th>
                      <th className="border-b border-gray-300 px-2 py-1 text-right">Marks</th>
                      <th className="border-b border-gray-300 px-2 py-1 text-right">Score</th>
                      <th className="border-b border-gray-300 px-2 py-1 text-right">Correct / wrong / not attempted</th>
                      <th className="border-b border-gray-300 px-2 py-1 text-right">Time used</th>
                      <th className="border-b border-gray-300 px-2 py-1" />
                    </tr>
                  </thead>
                  <tbody>
                    {[...shown]
                      .sort((a, b) => (b.rec.state.submittedAt ?? 0) - (a.rec.state.submittedAt ?? 0))
                      .map((r) => (
                        <tr key={r.rec.id}>
                          <td className="border-b border-gray-100 px-2 py-1 whitespace-nowrap">{new Date(r.rec.state.submittedAt ?? r.rec.createdAt).toLocaleString()}</td>
                          <td className="border-b border-gray-100 px-2 py-1">
                            {r.rec.test.title} <Badge tone={r.rec.test.mode === "year" ? "official" : "practice"}>{r.rec.test.mode === "year" ? "official paper" : "practice"}</Badge>
                          </td>
                          <td className="border-b border-gray-100 px-2 py-1 text-right tabular-nums whitespace-nowrap">
                            {formatMarks(r.marks)} / {formatMarks(r.max)}
                          </td>
                          <td className="border-b border-gray-100 px-2 py-1 text-right tabular-nums">{formatPct(r.pct)}</td>
                          <td className="border-b border-gray-100 px-2 py-1 text-right tabular-nums">
                            {r.correct} / {r.wrong} / {r.unattempted}
                          </td>
                          <td className="border-b border-gray-100 px-2 py-1 text-right whitespace-nowrap">{formatDuration(r.timeUsedMs)}</td>
                          <td className="border-b border-gray-100 px-2 py-1 text-right whitespace-nowrap">
                            <Link className="font-semibold text-[#147eb3] hover:underline" href={`/result?id=${encodeURIComponent(r.rec.id)}`}>
                              View
                            </Link>
                            <button
                              type="button"
                              className="ml-3 text-gray-500 hover:underline"
                              onClick={() => {
                                if (window.confirm(`Delete this result (${r.rec.test.title})? This cannot be undone unless you have exported it.`)) deleteAttempt(r.rec.id);
                              }}
                            >
                              Delete
                            </button>
                          </td>
                        </tr>
                      ))}
                  </tbody>
                </table>
              </div>
            ) : (
              <p className="text-gray-600">No finished tests of this kind yet.</p>
            )}
            {rows.length < records.length ? (
              <p className="mt-2 text-[13px] text-gray-600">
                {records.length - rows.length} result(s) could not be scored because their questions are no longer in the question bank.
              </p>
            ) : null}
          </section>
        </>
      )}
    </main>
  );
}
