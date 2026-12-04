"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { use, useEffect, useMemo, useState } from "react";
import { browser } from "react-dom";
import { accuracy, analyseAttempt, scorePct } from "@/domain/analysis";
import { formatDuration, formatMarks, formatPct, sourceLabel } from "@/domain/display";
import { formatYearList } from "@/domain/testBuilder";
import { buildExport } from "@/lib/attemptExport";
import { loadAttempt } from "@/lib/attemptStore";
import { type BankIndex, loadIndex, loadSolutionMap, type PublishedSolution } from "@/lib/bank";
import { scoreRecord, useBundles } from "@/lib/useBundles";
import { QuestionReview } from "./QuestionReview";
import { TallyCells, TallyHead, StrengthSummary, TopicTable } from "./TopicTable";
import { Badge, downloadText, StatTile } from "./ui";

function Section({ title, children, id }: { title: string; children: React.ReactNode; id?: string }) {
  return (
    <section className="mt-8" id={id}>
      <h2 className="mb-2 text-lg font-bold">{title}</h2>
      {children}
    </section>
  );
}

const Shell = ({ children }: { children: React.ReactNode }) => <main className="mx-auto w-full max-w-5xl px-5 py-8 text-[14px] text-gray-900">{children}</main>;

export default function ResultDashboard() {
  use(browser("Results are stored in this browser."));
  const id = useSearchParams().get("id") ?? "";
  const rec = useMemo(() => loadAttempt(id), [id]);
  const { bank, error } = useBundles(rec?.years ?? null, rec?.test.scoring ?? null);
  const [index, setIndex] = useState<BankIndex | null>(null);

  const [solutions, setSolutions] = useState<Map<string, PublishedSolution> | "loading" | null>("loading");

  useEffect(() => {
    loadIndex()
      .then(setIndex)
      .catch(() => setIndex(null)); // only used to order the topic table; the page works without it
  }, []);

  // worked solutions are shown only here, after submission, and in the question bank — never during a test
  const yearsKey = rec?.state.phase === "submitted" ? rec.years.join(",") : "";
  useEffect(() => {
    if (!yearsKey) return;
    let live = true;
    loadSolutionMap(yearsKey.split(",").map(Number))
      .then((m) => live && setSolutions(m))
      .catch(() => live && setSolutions(null));
    return () => {
      live = false;
    };
  }, [yearsKey]);

  const scored = useMemo(() => (rec && bank ? scoreRecord(rec, bank) : null), [rec, bank]);
  const analysis = useMemo(
    () =>
      rec && bank && scored
        ? analyseAttempt({
            test: rec.test,
            state: rec.state,
            questions: bank.questions,
            score: scored.score,
            countsAsAnswer: scored.countsAsAnswer,
            areaOrder: index?.syllabus.sections.flatMap((s) => s.areas.map((a) => a.name)),
          })
        : null,
    [rec, bank, scored, index],
  );

  if (!rec)
    return (
      <Shell>
        This result was not found in this browser. <Link href="/">Back to the tests</Link>
      </Shell>
    );
  if (rec.state.phase !== "submitted")
    return (
      <Shell>
        This attempt has not been submitted yet. <Link href={`/exam?id=${encodeURIComponent(id)}`}>Resume it</Link>
      </Shell>
    );
  if (error) return <Shell>Could not load the question bank: {error}</Shell>;
  if (bank && !scored) return <Shell>Some questions of this attempt are no longer in the question bank, so it cannot be scored.</Shell>;
  if (!analysis || !scored) return <Shell>Calculating…</Shell>;

  const { test } = rec;
  const a = analysis;
  const o = a.overall;
  const pct = scorePct(o);
  const acc = accuracy(o);
  const official = test.mode === "year";
  const years = a.byYear.map((y) => y.year);
  const notEvaluated = a.items.filter((i) => i.result.outcome === "not-evaluated");
  const linkedSkipped = a.items.filter((i) => i.result.outcome === "linked-not-evaluated");
  const mta = a.items.filter((i) => i.result.outcome === "mta");

  return (
    <Shell>
      <div className="flex flex-wrap items-center justify-between gap-2 text-[13px]">
        <Link className="font-semibold text-[#147eb3] hover:underline" href="/">
          ← Back to tests
        </Link>
        <span className="flex gap-4">
          <Link className="font-semibold text-[#147eb3] hover:underline" href="/history">
            All results
          </Link>
          <button
            type="button"
            className="font-semibold text-[#147eb3] hover:underline"
            onClick={() => downloadText(`gate-mn-result-${new Date(rec.createdAt).toISOString().slice(0, 10)}-${rec.id}.json`, buildExport([rec], new Date()))}
          >
            Export this result
          </button>
        </span>
      </div>

      <h1 className="mt-3 text-xl font-bold text-[#8c1d18]">{test.title} — result</h1>
      <div className="mt-1 flex flex-wrap items-center gap-2 text-gray-600">
        <Badge tone={official ? "official" : "practice"}>{official ? `Official paper · GATE ${years[0]}` : "Practice test · not an official paper"}</Badge>
        <span>
          {rec.candidateName} · submitted {rec.state.submittedAt ? new Date(rec.state.submittedAt).toLocaleString() : "—"}
          {rec.state.submitReason === "time-up" ? " (time up)" : ""}
        </span>
      </div>

      <section className="mt-5 rounded border border-gray-200 p-5">
        <div className="flex flex-wrap items-end gap-x-6 gap-y-2">
          <div>
            <div className="text-[13px] text-gray-600">Marks</div>
            <div className="text-5xl font-semibold leading-none">
              {formatMarks(o.marks)} <span className="text-2xl font-normal text-gray-500">/ {formatMarks(o.maxMarks)}</span>
            </div>
          </div>
          <div className="pb-1 text-gray-600">
            +{formatMarks(scored.score.positive)} for correct answers{o.mta ? " and marks to all" : ""}, −{formatMarks(scored.score.negative)} for wrong answers
          </div>
        </div>
        <div className="mt-4 flex flex-wrap gap-2">
          <StatTile label="Score" value={formatPct(pct)} note="of the marks available" />
          <StatTile label="Accuracy" value={formatPct(acc)} note={acc === null ? "no answers evaluated" : `${o.correct} of ${o.correct + o.wrong} evaluated answers`} />
          <StatTile label="Correct" value={String(o.correct)} />
          <StatTile label="Wrong" value={String(o.wrong)} />
          <StatTile label="Not attempted" value={String(o.unattempted)} />
          <StatTile label="Time used" value={formatDuration(a.timeUsedMs)} note={`of ${formatDuration(a.durationMs)}; ${formatDuration(o.questions ? a.timeUsedMs / o.questions : 0)} per question`} />
        </div>
        <p className="mt-4 text-[13px] text-gray-600">
          Scored against the official answer keys,{" "}
          {test.scoring === "reference-2027" ? "with GATE 2027 marking for every question" : official ? `with the marking rules of the GATE ${years[0]} paper` : "with the marking rules of each question's own year"}. No GATE score, rank or
          normalised marks are shown: the source papers give no data for them.
        </p>
      </section>

      {notEvaluated.length || linkedSkipped.length || mta.length || test.warnings.length ? (
        <section className="mt-4 rounded border border-[#f0c36d] bg-[#fffaf0] p-4 text-[13px]">
          <b>Notes on this result</b>
          <ul className="ml-5 mt-1 list-disc space-y-1">
            {notEvaluated.length ? (
              <li>
                Not evaluated (left out of the score and of the maximum, because the official key is blank or matches no option):{" "}
                {notEvaluated.map((i) => `${i.shownNo} (${sourceLabel(i.q)})`).join(", ")}.
              </li>
            ) : null}
            {linkedSkipped.length ? (
              <li>
                Linked answers not evaluated because the first question of the pair was not answered correctly, as the paper states: {linkedSkipped.map((i) => i.shownNo).join(", ")}.
              </li>
            ) : null}
            {mta.length ? <li>Marks to all (official key; full marks whether answered or not): {mta.map((i) => i.shownNo).join(", ")}.</li> : null}
            {test.warnings.map((w) => (
              <li key={w}>{w}</li>
            ))}
          </ul>
        </section>
      ) : null}

      <Section title="Section-wise">
        <div className="overflow-x-auto">
          <table className="w-full border-collapse text-[13px]">
            <TallyHead first="Section" />
            <tbody>
              {a.bySection.map((s) => (
                <tr key={s.code}>
                  <td className="border-b border-gray-100 px-2 py-1">{s.name}</td>
                  <TallyCells t={s} />
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Section>

      <Section title="Topic-wise (GATE 2027 MN syllabus)">
        <div className="mb-3 rounded border border-gray-200 p-3">
          <StrengthSummary a={a} />
          <p className="mt-2 text-[12px] text-gray-500">
            Ranked by score (net marks ÷ marks available) among topics with at least 3 evaluated questions. Topic tags were assigned automatically and have not yet been reviewed;
            questions with a low-confidence tag are counted in their own row.
          </p>
        </div>
        <TopicTable a={a} syllabus={index?.syllabus ?? null} />
      </Section>

      {a.byYear.length > 1 ? (
        <Section title={`Year-wise (questions from ${formatYearList(years)})`}>
          <div className="overflow-x-auto">
            <table className="w-full border-collapse text-[13px]">
              <TallyHead first="Paper" />
              <tbody>
                {a.byYear.map((y) => (
                  <tr key={y.year}>
                    <td className="border-b border-gray-100 px-2 py-1">GATE {y.year}</td>
                    <TallyCells t={y} />
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </Section>
      ) : null}

      <Section title="Question review" id="review">
        <p className="mb-2 text-[13px] text-gray-600">
          Each question is shown as printed in its official paper, with your answer, the official key and, where written, a worked solution (unofficial; the official key
          decides the score).
        </p>
        <QuestionReview items={a.items} solutions={solutions} />
      </Section>
    </Shell>
  );
}
