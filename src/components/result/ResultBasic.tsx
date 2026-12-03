"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { use, useMemo } from "react";
import { browser } from "react-dom";
import { scoredResponses } from "@/domain/attempt";
import { scoreAttempt } from "@/domain/scoring";
import { loadAttempt } from "@/lib/attemptStore";
import { useBundles } from "@/lib/useBundles";

/** Phase 2 result page: the score from the official key. The full analysis dashboard arrives in Phase 4. */
export default function ResultBasic() {
  use(browser("Results are stored in this browser."));
  const id = useSearchParams().get("id") ?? "";
  const rec = useMemo(() => loadAttempt(id), [id]);
  const { bank, error } = useBundles(rec?.years ?? null, rec?.test.scoring ?? null);

  const score = useMemo(() => {
    if (!rec || !bank) return null;
    const qs = rec.test.sections.flatMap((s) => s.questionIds.map((q) => bank.questions.get(q)!));
    const responses = scoredResponses(rec.state, (qid) => bank.rulesFor(bank.questions.get(qid)!).markedAnsweredEvaluated);
    return { qs, result: scoreAttempt(qs, responses, bank.rulesFor) };
  }, [rec, bank]);

  if (!rec) return <main className="p-10">This result was not found in this browser. <Link href="/">Back</Link></main>;
  if (rec.state.phase !== "submitted") return <main className="p-10">This attempt has not been submitted yet. <Link href={`/exam?id=${id}`}>Resume it</Link></main>;
  if (error) return <main className="p-10">Could not load the question bank: {error}</main>;
  if (!score) return <main className="p-10">Calculating…</main>;
  const { result } = score;
  const c = result.counts;
  const fmt = (v: number) => String(Number(v.toFixed(2)));
  return (
    <main className="mx-auto max-w-3xl px-5 py-8 text-[14px]">
      <h1 className="text-xl font-bold">{rec.test.title} — result</h1>
      <p className="text-gray-600">{rec.candidateName} · submitted {rec.state.submittedAt ? new Date(rec.state.submittedAt).toLocaleString() : ""}{rec.state.submitReason === "time-up" ? " (time up)" : ""}</p>
      <div className="mt-5 rounded border border-gray-200 p-5">
        <div className="text-3xl font-bold">
          {fmt(result.total)} <span className="text-lg font-normal text-gray-500">/ {result.maxMarks} marks</span>
        </div>
        <div className="mt-1 text-gray-600">
          +{fmt(result.positive)} for correct answers (including marks-to-all), −{fmt(result.negative)} for wrong MCQ answers
        </div>
        <table className="mt-4 w-full border-collapse text-[13px]">
          <tbody>
            {[
              ["Correct", c.correct],
              ["Wrong", c.wrong],
              ["Not attempted", c.unattempted],
              ["Marks to all (official key)", c.mta],
              ["Not evaluated (no usable official key)", c["not-evaluated"]],
              ["Linked answer not evaluated", c["linked-not-evaluated"]],
            ].map(([k, v]) => (
              <tr key={String(k)}>
                <td className="border px-2 py-1">{k}</td>
                <td className="border px-2 py-1 text-right">{v}</td>
              </tr>
            ))}
          </tbody>
        </table>
        <p className="mt-3 text-[12px] text-gray-500">
          Scored against the official answer key{rec.test.scoring === "reference-2027" ? " with GATE 2027 marking" : ` with the marking rules of each question's year`}. The full analysis (topic-wise performance, question review and worked solutions) arrives in Phase 4.
        </p>
      </div>
      <Link className="mt-6 inline-block font-semibold text-[#147eb3] hover:underline" href="/">
        ← Back to tests
      </Link>
    </main>
  );
}
