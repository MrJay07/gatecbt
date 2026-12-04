"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { use, useEffect, useMemo, useState, useSyncExternalStore } from "react";
import { browser } from "react-dom";
import type { QuestionType } from "@/domain/schema";
import { buildYearTest, type TestDefinition } from "@/domain/testBuilder";
import {
  attemptsSnapshot,
  deleteAttempt,
  getCandidateName,
  getLockSubmit,
  parseAttempts,
  setCandidateName,
  setLockSubmit,
  storeNewAttempt,
  subscribeAttempts,
} from "@/lib/attemptStore";
import { type BankIndex, loadIndex, loadYear } from "@/lib/bank";
import { PracticeSetup } from "./PracticeSetup";

/** Build a full-paper test for one year and store a fresh attempt for it. Returns the attempt id. */
async function createYearAttempt(year: number, allowEarlySubmit: boolean): Promise<string> {
  const b = await loadYear(year);
  const test = buildYearTest(b.paper, b.rules, b.reference, { allowEarlySubmit });
  return storeNewAttempt(test, Object.fromEntries(b.paper.questions.map((q) => [q.id, q.type])));
}

const RECENT = 5;

export default function Home() {
  use(browser("Attempts and your name are stored in this browser."));
  const router = useRouter();
  const [name, setName] = useState(() => getCandidateName());
  const [index, setIndex] = useState<BankIndex | null>(null);
  const attemptsRaw = useSyncExternalStore(subscribeAttempts, attemptsSnapshot, () => "[]");
  const attempts = useMemo(() => parseAttempts(attemptsRaw), [attemptsRaw]);
  // Submit works at any time unless the learner chooses the official CBT's lock (remembered in this browser)
  const [lockSubmit, setLock] = useState(() => getLockSubmit());
  const [busy, setBusy] = useState<number | "practice" | null>(null);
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
      const id = await createYearAttempt(year, !lockSubmit);
      router.push(`/exam?id=${encodeURIComponent(id)}`);
      // this page stays mounted (hidden) after navigation, so reset it for when the user comes back
      setBusy(null);
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
      setBusy(null);
    }
  }

  function startPractice(test: TestDefinition, types: Record<string, QuestionType>) {
    setBusy("practice");
    setError(null);
    try {
      setCandidateName(name);
      const id = storeNewAttempt(test, types);
      router.push(`/exam?id=${encodeURIComponent(id)}`);
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
    }
    setBusy(null);
  }

  const inProgress = attempts.filter((a) => a.phase !== "submitted");
  const done = attempts.filter((a) => a.phase === "submitted");

  return (
    <main className="mx-auto w-full max-w-4xl px-5 py-8 text-[14px] text-gray-900">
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
          <input
            type="checkbox"
            className="mt-1"
            checked={lockSubmit}
            onChange={(e) => {
              setLock(e.target.checked);
              setLockSubmit(e.target.checked);
            }}
          />
          <span>
            Lock Submit until the time ends, like the real exam (full papers and full pattern tests).{" "}
            <span className="text-gray-500">
              Off by default: you can submit whenever you like. The official CBT keeps Submit locked for the whole test; tick this to practise under that rule. It
              applies to tests you start after ticking it. Topic tests can always be submitted.
            </span>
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
          <div className="mt-2 overflow-x-auto">
          <table className="w-full border-collapse text-[13px]">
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
          </div>
        )}
      </section>

      <section className="mt-8">
        <h2 className="text-lg font-bold">Practice tests (topic-wise, year + topic, full pattern)</h2>
        {index ? (
          <PracticeSetup index={index} allowEarlySubmit={!lockSubmit} busy={busy === "practice"} onStart={startPractice} />
        ) : (
          <p className="mt-2 text-gray-500">Loading the question bank…</p>
        )}
      </section>

      <section className="mt-8 rounded border border-gray-200 px-4 py-3">
        <h2 className="text-lg font-bold">Question bank</h2>
        <p className="text-gray-600">
          Read any past question with its official key and worked solution, by year or by topic, with no timer.{" "}
          <Link className="font-semibold text-[#147eb3] hover:underline" href="/bank">
            Browse the question bank →
          </Link>
        </p>
      </section>

      <section className="mt-8">
        <div className="flex flex-wrap items-baseline justify-between gap-2">
          <h2 className="text-lg font-bold">Your results (stored on this device)</h2>
          <Link className="font-semibold text-[#147eb3] hover:underline" href="/history">
            All results, progress chart, export and import →
          </Link>
        </div>
        {done.length ? (
          <ul className="mt-2 divide-y rounded border border-gray-200">
            {done.slice(0, RECENT).map((a) => (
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
        ) : (
          <p className="mt-2 text-gray-500">No finished tests yet.</p>
        )}
      </section>

      <p className="mt-10 border-t border-gray-200 pt-3 text-[12px] text-gray-500">
        Worked solutions are unofficial (AI-prepared) and the official keys decide every score.{" "}
        <Link className="text-[#147eb3] underline" href="/review">
          Subject experts: review topics, solutions and question text
        </Link>
        .
      </p>
    </main>
  );
}
