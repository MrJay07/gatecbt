"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { use, useCallback, useEffect, useMemo, useState } from "react";
import { browser } from "react-dom";
import { type AttemptAction, attemptReducer } from "@/domain/attempt";
import { type AttemptRecord, loadAttempt, saveAttempt, type UiPhase } from "@/lib/attemptStore";
import { useBundles } from "@/lib/useBundles";
import { CompletedScreen, ConfirmScreen, SummaryScreen } from "./EndScreens";
import { ExamScreen } from "./ExamScreen";
import { InstructionsScreen, LoginScreen } from "./Instructions";

const LIVE_PHASES: UiPhase[] = ["exam", "summary", "confirm"];

export default function ExamApp() {
  use(browser("The attempt is saved in this browser's local storage."));
  const id = useSearchParams().get("id");
  return id ? <Exam key={id} id={id} /> : <Missing />;
}

function Missing() {
  return (
    <main style={{ padding: 40, fontFamily: "Arial" }}>
      <p>This attempt could not be found in this browser.</p>
      <Link href="/">Back to the test list</Link>
    </main>
  );
}

function Exam({ id }: { id: string }) {
  const router = useRouter();
  const [rec, setRec] = useState<AttemptRecord | null>(() => loadAttempt(id));
  const [now, setNow] = useState(() => Date.now());
  const { bank, error } = useBundles(rec?.years ?? null, rec?.test.scoring ?? null);

  // persist every change immediately (refresh / closed tab resumes here)
  useEffect(() => {
    if (rec) saveAttempt(rec);
  }, [rec]);

  // an action (including the clock tick) that ends the test moves an exam screen straight to the completion page
  const dispatch = useCallback(
    (a: AttemptAction) =>
      setRec((r) => {
        if (!r) return r;
        const state = attemptReducer(r.state, a);
        const uiPhase = state.phase === "submitted" && LIVE_PHASES.includes(r.uiPhase) ? "completed" : r.uiPhase;
        return { ...r, state, uiPhase };
      }),
    [],
  );
  const setPhase = useCallback((uiPhase: UiPhase) => setRec((r) => (r ? { ...r, uiPhase } : r)), []);

  const live = rec !== null && rec.state.phase === "in-progress" && LIVE_PHASES.includes(rec.uiPhase);

  // clock: re-render every second and let the state machine account time / end the test at the deadline
  useEffect(() => {
    if (!live) return;
    const t = window.setInterval(() => {
      const n = Date.now();
      setNow(n);
      dispatch({ type: "tick", now: n });
    }, 1000);
    return () => window.clearInterval(t);
  }, [live, dispatch]);

  // accidental navigation: warn on reload/close, block the browser Back button during the test
  useEffect(() => {
    if (!live) return;
    const beforeUnload = (e: BeforeUnloadEvent) => {
      e.preventDefault();
      e.returnValue = "";
    };
    const onPop = () => {
      window.history.pushState({ exam: true }, "");
      window.alert("The test is in progress. Use Submit to finish; your answers are saved automatically.");
    };
    window.history.pushState({ exam: true }, "");
    window.addEventListener("beforeunload", beforeUnload);
    window.addEventListener("popstate", onPop);
    return () => {
      window.removeEventListener("beforeunload", beforeUnload);
      window.removeEventListener("popstate", onPop);
    };
  }, [live]);

  const ordered = useMemo(() => (rec && bank ? rec.test.sections.flatMap((s) => s.questionIds.map((qid) => bank.questions.get(qid)!)) : []), [rec, bank]);

  if (!rec) return <Missing />;
  if (error) return <main style={{ padding: 40, fontFamily: "Arial" }}>Could not load the question bank: {error}</main>;
  if (!bank) return <main style={{ padding: 40, fontFamily: "Arial" }}>Loading the question paper…</main>;
  const missing = ordered.some((q) => !q);
  if (missing) return <main style={{ padding: 40, fontFamily: "Arial" }}>Some questions of this attempt are no longer in the bank.</main>;

  const { test, state, candidateName } = rec;
  switch (rec.uiPhase) {
    case "login":
      return <LoginScreen candidateName={candidateName} onSignIn={() => setPhase("instructions-1")} />;
    case "instructions-1":
    case "instructions-2":
      return (
        <InstructionsScreen
          page={rec.uiPhase === "instructions-1" ? 1 : 2}
          candidateName={candidateName}
          test={test}
          questions={ordered}
          rules={bank.rulesFor}
          onNext={() => setPhase("instructions-2")}
          onPrevious={() => setPhase("instructions-1")}
          onBegin={() => {
            const n = Date.now();
            setNow(n);
            setRec((r) => (r ? { ...r, uiPhase: "exam", state: attemptReducer(r.state, { type: "start", now: n }) } : r));
          }}
        />
      );
    case "exam":
      return (
        <ExamScreen
          test={test}
          state={state}
          questions={bank.questions}
          rulesFor={bank.rulesFor}
          candidateName={candidateName}
          now={now}
          dispatch={dispatch}
          onSubmit={() => setPhase("summary")}
        />
      );
    case "summary":
      return <SummaryScreen title={test.title} candidateName={candidateName} state={state} onYes={() => setPhase("confirm")} onNo={() => setPhase("exam")} />;
    case "confirm":
      return (
        <ConfirmScreen
          title={test.title}
          candidateName={candidateName}
          onOk={() => {
            dispatch({ type: "submit", now: Date.now() });
            setPhase("completed");
          }}
          onCancel={() => setPhase("exam")}
        />
      );
    case "completed":
      return <CompletedScreen title={test.title} candidateName={candidateName} timeUp={state.submitReason === "time-up"} onExit={() => router.push(`/result?id=${encodeURIComponent(id)}`)} />;
  }
}
