"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { type AttemptAction, type AttemptState, canSubmit, currentQuestionId, type QStatus, sectionSummaries } from "@/domain/attempt";
import { sourceLabel } from "@/domain/display";
import { type EffectiveRules, negativeLabel } from "@/domain/rules";
import type { Question } from "@/domain/schema";
import { formatClock, remainingMs, submitLockedTooltip } from "@/domain/timer";
import type { TestDefinition } from "@/domain/testBuilder";
import { Calculator } from "./Calculator";
import { GeneralInstructions, PaperInstructions } from "./Instructions";
import { Avatar, CalculatorIcon, Footer, Header, STATUS_LABEL, StatusShape, SubHeader } from "./parts";
import { AnswerControls, Snapshot } from "./QuestionView";
import s from "./cbt.module.css";

interface Props {
  test: TestDefinition;
  state: AttemptState;
  questions: Map<string, Question>;
  rulesFor: (q: Question) => EffectiveRules;
  candidateName: string;
  now: number;
  dispatch: (a: AttemptAction) => void;
  onSubmit: () => void;
}

const LEGEND: QStatus[] = ["answered", "notAnswered", "notVisited", "marked", "answeredMarked"];

/** An action as the UI raises it; the time is stamped when the click happens. */
type ActionInput = AttemptAction extends infer A ? (A extends { now: number } ? Omit<A, "now"> : never) : never;
const stamp = (a: ActionInput): AttemptAction => ({ ...a, now: Date.now() }) as AttemptAction;

function SectionInfo({ counts }: { counts: ReturnType<typeof sectionSummaries>[number] }) {
  return (
    <table style={{ borderCollapse: "collapse", fontSize: 11 }}>
      <tbody>
        {LEGEND.map((st) => (
          <tr key={st}>
            <td style={{ padding: "2px 6px 2px 0" }}>
              <StatusShape status={st} label={counts[st]} size="legend" />
            </td>
            <td>{STATUS_LABEL[st]}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

function QuestionPaperModal({ test, questions, rulesFor, onClose }: { test: TestDefinition; questions: Map<string, Question>; rulesFor: (q: Question) => EffectiveRules; onClose: () => void }) {
  return (
    <div className={s.overlay} role="dialog" aria-modal="true" aria-label="Question Paper" onClick={onClose}>
      <div className={s.modal} onClick={(e) => e.stopPropagation()}>
        <div className={s.modalBar}>
          <span>Question Paper</span>
          <button type="button" className={s.modalClose} onClick={onClose} autoFocus>
            Close ✕
          </button>
        </div>
        <div className={s.modalBody} tabIndex={0} role="region" aria-label="Question paper">
          <div className={s.qpNote}>Note that the timer is ticking while you read this question paper. Close this page to return to answering the questions.</div>
          {test.sections.map((sec) => (
            <section key={sec.code}>
              <h3 className={s.qpSection}>{sec.name}</h3>
              {sec.questionIds.map((id, i) => {
                const q = questions.get(id)!;
                const r = rulesFor(q);
                return (
                  <div key={id} className={s.qpItem}>
                    <div style={{ fontWeight: "bold", marginBottom: 6 }}>
                      Q.{i + 1}){test.mode !== "year" ? <span className={s.qSource}>{sourceLabel(q)}</span> : null}
                    </div>
                    <Snapshot q={q} />
                    <div className={s.qpMeta}>
                      Question Type: <b>{q.type}</b> ; Marks for correct answer: <span className={s.markPos}>{q.marks}</span> ; Negative Marks:{" "}
                      <span className={s.markNeg}>{negativeLabel(q, r)}</span>
                    </div>
                  </div>
                );
              })}
            </section>
          ))}
        </div>
      </div>
    </div>
  );
}

function InstructionsModal({ test, questions, rulesFor, onClose }: { test: TestDefinition; questions: Question[]; rulesFor: (q: Question) => EffectiveRules; onClose: () => void }) {
  return (
    <div className={s.overlay} role="dialog" aria-modal="true" aria-label="Instructions" onClick={onClose}>
      <div className={s.modal} onClick={(e) => e.stopPropagation()}>
        <div className={s.modalBar}>
          <span>Instructions</span>
          <button type="button" className={s.modalClose} onClick={onClose} autoFocus>
            Close ✕
          </button>
        </div>
        <div className={`${s.modalBody} ${s.instrBody}`} tabIndex={0} role="region" aria-label="Instructions">
          <GeneralInstructions durationMinutes={test.durationMinutes} />
          <PaperInstructions test={test} questions={questions} rules={rulesFor} />
        </div>
      </div>
    </div>
  );
}

export function ExamScreen({ test, state, questions, rulesFor, candidateName, now, dispatch, onSubmit }: Props) {
  const [calcOpen, setCalcOpen] = useState(false);
  // on a narrow screen the palette is a drawer over the question, so it starts closed (its tab opens it)
  const [collapsed, setCollapsed] = useState(() => window.matchMedia("(max-width: 900px)").matches);
  const [showQP, setShowQP] = useState(false);
  const [showInstr, setShowInstr] = useState(false);
  const [infoFor, setInfoFor] = useState<number | null>(null);
  const qArea = useRef<HTMLDivElement>(null);
  const palette = useRef<Map<string, HTMLButtonElement>>(new Map());

  const { section: si, index: qi } = state.cursor;
  const sec = state.sections[si];
  const qid = currentQuestionId(state);
  const q = questions.get(qid)!;
  const rules = rulesFor(q);
  const summaries = useMemo(() => sectionSummaries(state), [state]);
  const allQuestions = useMemo(() => test.sections.flatMap((x) => x.questionIds.map((id) => questions.get(id)!)), [test, questions]);
  const left = state.deadline ? remainingMs(state.deadline, now) : state.durationMs;
  const submitOk = canSubmit(state, now);
  // "*" only when the rule for THIS question's type is not stated by its paper
  const fallbackNote = rules.fallbackFields.includes(q.type === "MCQ" ? "mcqNegative" : q.type === "NAT" ? "natNegative" : "msqNegative")
    ? `Not stated in the GATE ${q.year} paper; GATE 2027 reference value used (unverified for ${q.year}).`
    : undefined;

  // Escape closes the open pop-up (Question Paper, Instructions)
  useEffect(() => {
    if (!showQP && !showInstr) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key !== "Escape") return;
      setShowQP(false);
      setShowInstr(false);
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [showQP, showInstr]);

  // new question → scroll to top, keep the palette button in view
  useEffect(() => {
    qArea.current?.scrollTo({ top: 0 });
    palette.current.get(qid)?.scrollIntoView({ block: "nearest" });
  }, [qid]);

  const act = (a: ActionInput) => dispatch(stamp(a));

  const paletteKeys = (e: React.KeyboardEvent, index: number) => {
    const n = sec.questionIds.length;
    const step = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : e.key === "ArrowDown" ? 4 : e.key === "ArrowUp" ? -4 : 0;
    if (!step) return;
    e.preventDefault();
    const next = Math.min(n - 1, Math.max(0, index + step));
    palette.current.get(sec.questionIds[next])?.focus();
  };

  return (
    <div className={s.root}>
      <Header />
      <SubHeader title={test.title}>
        <button type="button" className={s.linkBtn} onClick={() => setShowInstr(true)}>
          <span className={`${s.dot} ${s.dotBlue}`}>i</span> Instructions
        </button>
        <button type="button" className={s.linkBtn} onClick={() => setShowQP(true)}>
          <span className={`${s.dot} ${s.dotGreen}`}>≡</span> Question Paper
        </button>
      </SubHeader>
      <div className={s.body}>
        <main className={s.left} aria-label="Question area">
          <div className={s.groupRow}>
            <span className={s.groupTab}>
              {test.title.replace(/ —.*$/, "")} <span className={s.infoIcon}>i</span>
            </span>
            <button type="button" className={s.calcIconBtn} aria-label={calcOpen ? "Close calculator" : "Open calculator"} title="Calculator" onClick={() => setCalcOpen((o) => !o)}>
              <CalculatorIcon />
            </button>
          </div>
          <div className={s.sectionsBar}>
            <span className={s.sectionsLabel}>Sections</span>
            <span className={s.timeLeft} role="timer" aria-live="off">
              Time Left : <b>{formatClock(left)}</b>
            </span>
          </div>
          {/* section switches: buttons (not ARIA tabs: there are no tab panels, and each carries an info button) */}
          <div className={s.sectionTabs} role="group" aria-label="Sections">
            {state.sections.map((x, i) => (
              <span key={x.code} className={`${s.sectionTab} ${i === si ? s.sectionTabActive : ""}`}>
                <button
                  type="button"
                  aria-pressed={i === si}
                  className={s.tabBtn}
                  title={x.name}
                  onClick={() => act({ type: "gotoSection", section: i })}
                >
                  <span className={s.tabName}>{x.name}</span>
                </button>
                <span
                  className={s.infoIcon}
                  tabIndex={0}
                  role="button"
                  aria-label={`${x.name} summary`}
                  onMouseEnter={() => setInfoFor(i)}
                  onMouseLeave={() => setInfoFor(null)}
                  onFocus={() => setInfoFor(i)}
                  onBlur={() => setInfoFor(null)}
                >
                  i
                </span>
                {infoFor === i ? (
                  <span className={s.sectionPopup} role="tooltip">
                    <SectionInfo counts={summaries[i]} />
                  </span>
                ) : null}
              </span>
            ))}
          </div>
          <div className={s.qTypeRow}>
            <span className={s.qType}>Question Type: {q.type}</span>
            <span className={s.marksInfo} title={fallbackNote}>
              Marks for correct answer: <span className={s.markPos}>{q.marks}</span> | Negative Marks: <span className={s.markNeg}>{negativeLabel(q, rules)}</span>
              {fallbackNote ? " *" : ""}
            </span>
          </div>
          <div className={s.qNoRow}>
            <span>
              Question No . {qi + 1}
              {test.mode !== "year" ? <span className={s.qSource}>{sourceLabel(q)}</span> : null}
            </span>
            <button type="button" className={s.scrollArrow} aria-label="Scroll to bottom of question" onClick={() => qArea.current?.scrollTo({ top: qArea.current.scrollHeight, behavior: "smooth" })}>
              ↓
            </button>
          </div>
          <div className={s.qArea} ref={qArea} tabIndex={-1}>
            <Snapshot q={q} />
            <AnswerControls q={q} draft={state.draft} onSelect={(letter) => act({ type: "selectOption", letter })} onNat={(text) => act({ type: "setNat", text })} />
            <div style={{ height: 8 }} />
            <button type="button" className={`${s.scrollArrow} ${s.scrollTop}`} aria-label="Scroll to top of question" onClick={() => qArea.current?.scrollTo({ top: 0, behavior: "smooth" })}>
              ↑
            </button>
          </div>
          <div className={s.bottomBar}>
            <div className={s.btnRow}>
              <button type="button" className={s.btn} onClick={() => act({ type: "markAndNext" })}>
                Mark for Review &amp; Next
              </button>
              <button type="button" className={s.btn} onClick={() => act({ type: "clearResponse" })}>
                Clear Response
              </button>
            </div>
            <div className={s.btnRow}>
              {qi > 0 ? (
                <button type="button" className={s.btn} onClick={() => act({ type: "previous" })}>
                  Previous
                </button>
              ) : null}
              <button type="button" className={`${s.btn} ${s.btnPrimary}`} onClick={() => act({ type: "saveAndNext" })}>
                Save &amp; Next
              </button>
            </div>
          </div>
        </main>

        {collapsed ? (
          <button type="button" className={s.collapseTab} style={{ right: 0 }} aria-label="Show question palette" onClick={() => setCollapsed(false)}>
            ‹
          </button>
        ) : null}
        <aside className={`${s.right} ${collapsed ? s.rightCollapsed : ""}`} aria-label="Question palette">
          <button type="button" className={s.collapseTab} style={{ left: -17 }} aria-label="Hide question palette" onClick={() => setCollapsed(true)}>
            ›
          </button>
          <div className={s.candidate}>
            <Avatar className={s.photo} />
            <div className={s.candName}>{candidateName}</div>
          </div>
          <div className={s.legend} aria-label="Question status legend">
            {LEGEND.map((st) => (
              <div key={st} className={`${s.legendItem} ${st === "answeredMarked" ? s.legendWide : ""}`}>
                <StatusShape status={st} label={summaries[si][st]} size="legend" />
                <span>{STATUS_LABEL[st]}</span>
              </div>
            ))}
          </div>
          <div className={s.secHeader} title={sec.name}>
            {sec.name}
          </div>
          <div className={s.chooseQ} id="chooseQuestion">
            Choose a Question
          </div>
          <div className={s.palette} role="group" aria-labelledby="chooseQuestion">
            {sec.questionIds.map((id, i) => {
              const st = state.q[id].status;
              return (
                <StatusShape
                  key={id}
                  status={st}
                  label={i + 1}
                  size="palette"
                  current={i === qi}
                  ariaLabel={`Question ${i + 1}, ${STATUS_LABEL[st]}`}
                  tabIndex={i === qi ? 0 : -1}
                  buttonRef={(el) => {
                    if (el) palette.current.set(id, el);
                    else palette.current.delete(id);
                  }}
                  onKeyDown={(e) => paletteKeys(e, i)}
                  onClick={() => {
                    act({ type: "goto", section: si, index: i });
                    if (window.matchMedia("(max-width: 900px)").matches) setCollapsed(true);
                  }}
                />
              );
            })}
          </div>
          <div className={s.submitArea}>
            <button
              type="button"
              className={`${s.btn} ${s.btnPrimary}`}
              disabled={!submitOk}
              title={!submitOk && state.deadline ? submitLockedTooltip(state.deadline, now) : undefined}
              onClick={onSubmit}
            >
              Submit
            </button>
          </div>
        </aside>
      </div>
      <Footer />
      {calcOpen ? <Calculator onClose={() => setCalcOpen(false)} /> : null}
      {showQP ? <QuestionPaperModal test={test} questions={questions} rulesFor={rulesFor} onClose={() => setShowQP(false)} /> : null}
      {showInstr ? <InstructionsModal test={test} questions={allQuestions} rulesFor={rulesFor} onClose={() => setShowInstr(false)} /> : null}
    </div>
  );
}
