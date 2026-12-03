"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { use, useEffect, useMemo, useState, useSyncExternalStore } from "react";
import { browser } from "react-dom";
import { createAttempt } from "@/domain/attempt";
import { buildYearTest } from "@/domain/testBuilder";
import {
  attemptsSnapshot,
  deleteAttempt,
  getCandidateName,
  newAttemptId,
  parseAttempts,
  saveAttempt,
  setCandidateName,
  subscribeAttempts,
} from "@/lib/attemptStore";
import { type BankIndex, loadIndex, loadYear } from "@/lib/bank";

/** Build a full-paper test for one year and store a fresh attempt for it. Returns the attempt id. */
async function createYearAttempt(year: number, allowEarlySubmit: boolean): Promise<string> {
  const b = await loadYear(year);
  const test = buildYearTest(b.paper, b.rules, b.reference, { allowEarlySubmit });
  const id = newAttemptId();
  const state = createAttempt({
    id,
    testId: test.id,
    sections: test.sections,
    types: Object.fromEntries(b.paper.questions.map((q) => [q.id, q.type])),
    durationMinutes: test.durationMinutes,
    submitLocked: test.submitLocked,
  });
  saveAttempt({ version: 1, id, createdAt: Date.now(), candidateName: getCandidateName(), years: [year], test, uiPhase: "login", state });
  return id;
}

export default function Home() {
  use(browser("Attempts and your name are stored in this browser."));
  const router = useRouter();
  const [name, setName] = useState(() => getCandidateName());
  const [index, setIndex] = useState<BankIndex | null>(null);
  const attemptsRaw = useSyncExternalStore(subscribeAttempts, attemptsSnapshot, () => "[]");
  const attempts = useMemo(() => parseAttempts(attemptsRaw), [attemptsRaw]);
  const [earlySubmit, setEarlySubmit] = useState(false);
  const [busy, setBusy] = useState<number | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadIndex()
      .then(setIndex)
      .catch((e: unknown) => setError(e instanceof Error ? e.message : String(e)));
  }, []);

  async function start(year: number) {
    setBusy(year);
    setError(null);
    try {
      setCandidateName(name);
      const id = await createYearAttempt(year, earlySubmit);
      router.push(`/exam?id=${encodeURIComponent(id)}`);
      // this page stays mounted (hidden) after navigation, so reset it for when the user comes back
      setBusy(null);
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
      setBusy(null);
    }
  }

  const inProgress = attempts.filter((a) => a.phase !== "submitted");
  const done = attempts.filter((a) => a.phase === "submitted");

  return (
    <main className="mx-auto max-w-4xl px-5 py-8 text-[14px] text-gray-900">
      <h1 className="text-2xl font-bold text-[#8c1d18]">GATE Mining Engineering (MN) — Practice CBT</h1>
      <p className="mt-1 text-gray-600">
        Unofficial practice tests in the GATE computer-based-test format, built from the official question papers and answer keys (2007–2026).
      </p>

      <section className="mt-6 rounded border border-gray-200 p-4">
        <label className="flex flex-wrap items-center gap-3">
          <span className="font-semibold">Name shown on the exam screen</span>
          <input
            className="rounded border border-gray-300 px-2 py-1"
            value={name}
            maxLength={40}
            onChange={(e) => setName(e.target.value)}
            onBlur={() => setCandidateName(name)}
          />
        </label>
        <label className="mt-3 flex items-start gap-2 text-[13px]">
          <input type="checkbox" className="mt-1" checked={earlySubmit} onChange={(e) => setEarlySubmit(e.target.checked)} />
          <span>
            Allow submitting before the time ends. <span className="text-gray-500">Off by default: like the official CBT, Submit stays locked until the timer reaches zero.</span>
          </span>
        </label>
      </section>

      {inProgress.length ? (
        <section className="mt-6">
          <h2 className="text-lg font-bold">Continue where you left off</h2>
          <ul className="mt-2 divide-y rounded border border-gray-200">
            {inProgress.map((a) => (
              <li key={a.id} className="flex items-center justify-between gap-3 px-4 py-2">
                <span>
                  {a.title} <span className="text-gray-500">· started {new Date(a.createdAt).toLocaleString()}</span>
                </span>
                <span className="flex gap-3">
                  <Link className="font-semibold text-[#147eb3] hover:underline" href={`/exam?id=${encodeURIComponent(a.id)}`}>
                    Resume
                  </Link>
                  <button
                    type="button"
                    className="text-gray-500 hover:underline"
                    onClick={() => {
                      if (window.confirm("Discard this unfinished attempt? This cannot be undone.")) deleteAttempt(a.id);
                    }}
                  >
                    Discard
                  </button>
                </span>
              </li>
            ))}
          </ul>
        </section>
      ) : null}

      <section className="mt-6">
        <h2 className="text-lg font-bold">Full papers (official structure, duration and marking of each year)</h2>
        {error ? <p className="mt-2 text-red-700">{error}</p> : null}
        {!index ? (
          <p className="mt-2 text-gray-500">Loading the list of papers…</p>
        ) : (
          <table className="mt-2 w-full border-collapse text-[13px]">
            <thead>
              <tr className="bg-gray-100 text-left">
                <th className="border px-2 py-1">Year</th>
                <th className="border px-2 py-1">Questions in bank</th>
                <th className="border px-2 py-1">Exam rules</th>
                <th className="border px-2 py-1">Status</th>
                <th className="border px-2 py-1" />
              </tr>
            </thead>
            <tbody>
              {[...index.years].reverse().map((y) => (
                <tr key={y.year}>
                  <td className="border px-2 py-1 font-semibold">{y.year}</td>
                  <td className="border px-2 py-1">
                    {y.questions}/{y.expected}
                  </td>
                  <td className="border px-2 py-1">
                    {y.rules === "paper-stated"
                      ? "stated in the paper"
                      : y.rules === "brochure-confirmed"
                        ? "official GATE brochure"
                        : y.rules === "partial"
                          ? "partly stated; rest from GATE 2027 reference"
                          : "not available; GATE 2027 reference used (unverified)"}
                  </td>
                  <td className="border px-2 py-1">{y.available ? (y.status === "complete" ? "complete" : "available — incomplete data noted in the test") : "not imported yet"}</td>
                  <td className="border px-2 py-1 text-right">
                    {y.available ? (
                      <button type="button" className="rounded bg-[#147eb3] px-3 py-1 font-semibold text-white disabled:opacity-60" disabled={busy !== null} onClick={() => start(y.year)}>
                        {busy === y.year ? "Preparing…" : "Start"}
                      </button>
                    ) : (
                      <span className="text-gray-400">—</span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
        <p className="mt-2 text-[12px] text-gray-500">Topic-wise, year + topic and full-pattern practice tests arrive in Phase 4.</p>
      </section>

      {done.length ? (
        <section className="mt-6">
          <h2 className="text-lg font-bold">Your results (stored on this device)</h2>
          <ul className="mt-2 divide-y rounded border border-gray-200">
            {done.map((a) => (
              <li key={a.id} className="flex items-center justify-between px-4 py-2">
                <span>
                  {a.title} <span className="text-gray-500">· {new Date(a.createdAt).toLocaleString()}</span>
                </span>
                <Link className="font-semibold text-[#147eb3] hover:underline" href={`/result?id=${encodeURIComponent(a.id)}`}>
                  View result
                </Link>
              </li>
            ))}
          </ul>
        </section>
      ) : null}
    </main>
  );
}
