"use client";

import { useState } from "react";
import type { EffectiveRules } from "@/domain/rules";
import type { Question } from "@/domain/schema";
import type { TestDefinition } from "@/domain/testBuilder";
import { Avatar, Footer, Header, StatusShape } from "./parts";
import s from "./cbt.module.css";

/** General instructions: the same rules as the reference, in our own words. */
export function GeneralInstructions({ durationMinutes }: { durationMinutes: number }) {
  return (
    <div>
      <h2>General Instructions</h2>
      <p>
        <b>Please read the following carefully.</b>
      </p>
      <ol>
        <li>
          The duration of this test is <b>{durationMinutes} minutes</b>. The countdown timer at the top right of the screen shows the time left.
        </li>
        <li>When the timer reaches zero, the test ends automatically. You do not need to submit your responses.</li>
        <li>
          The screen has two panels. The left panel shows one question at a time. The right panel, below your name, shows the question palette and
          question numbers.
        </li>
        <li>
          The question palette shows the status of each question with these symbols:
          <table>
            <tbody>
              {(
                [
                  ["notVisited", "1", "You have NOT visited the question yet."],
                  ["notAnswered", "2", "You have NOT answered the question."],
                  ["answered", "3", "You have answered the question. This will be evaluated."],
                  ["marked", "4", "You have NOT answered the question but have marked it for review."],
                  ["answeredMarked", "5", "You have answered the question and marked it for review. This will also be evaluated."],
                ] as const
              ).map(([st, n, text]) => (
                <tr key={st}>
                  <td>
                    <StatusShape status={st} label={n} size="legend" />
                  </td>
                  <td style={{ textAlign: "left" }}>{text}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </li>
        <li>Use the black tab at the edge of the question palette to collapse it and enlarge the question area; click it again to bring the palette back.</li>
        <li>An on-screen scientific calculator is available from the calculator icon above the question area. Physical calculators are not used.</li>
        <li>Each question carries one or two marks, as shown on the screen. Questions not attempted score zero.</li>
        <li>Use rough paper for working. Nothing typed elsewhere is part of your answer.</li>
      </ol>
      <p>
        <b>Navigating through sections</b>
      </p>
      <ol start={9}>
        <li>The paper has the sections listed in the paper-specific instructions. Section names are shown as tabs above the question area.</li>
        <li>Click a section tab to view its questions. The current section&apos;s tab is highlighted.</li>
        <li>Save &amp; Next on the last question of a section takes you to the first question of the next section.</li>
        <li>You can move between sections and questions at any time during the test.</li>
        <li>Hover over or focus the (i) icon on a section tab to see that section&apos;s summary.</li>
      </ol>
      <p>
        <b>Navigating to a question</b>
      </p>
      <ol start={14}>
        <li>
          <b>Save &amp; Next</b> saves your answer to the current question and goes to the next question.
        </li>
        <li>
          <b>Mark for Review &amp; Next</b> saves your answer, marks the question for review and goes to the next question.
        </li>
        <li>
          Clicking a question number in the palette takes you to that question <b>without saving</b> the answer to the current question.
        </li>
      </ol>
      <p>
        <b>Answering a question</b>
      </p>
      <ol start={17}>
        <li>
          <b>Multiple Choice Questions (MCQ)</b> have exactly one correct option, chosen with a round button. Click the chosen option again, or Clear
          Response, to deselect it. Negative marking for wrong MCQ answers is given in the paper-specific instructions.
        </li>
        <li>
          <b>Multiple Select Questions (MSQ)</b> have one or more correct options, chosen with square check boxes. Only the exact set of correct options
          scores.
        </li>
        <li>
          <b>Numerical Answer Type (NAT)</b> questions are answered with the on-screen number pad below the question (number keys on your keyboard also
          work). Clear Response empties the answer.
        </li>
        <li>
          Questions appear exactly as printed in the official paper (a snapshot of the original page). Select your answer with the controls below each
          question.
        </li>
      </ol>
    </div>
  );
}

function countBy(questions: Question[], code: string, marks: number) {
  return questions.filter((q) => q.section === code && q.marks === marks).length;
}

/** Paper-specific instructions, generated from the test's own questions and rule set. */
export function PaperInstructions({ test, questions, rules }: { test: TestDefinition; questions: Question[]; rules: (q: Question) => EffectiveRules }) {
  const total = questions.reduce((t, q) => t + q.marks, 0);
  const types = Array.from(new Set(questions.map((q) => q.type)));
  const sample = questions[0];
  const r = sample ? rules(sample) : null;
  const fallback = r?.fallbackFields.filter((f) => f === "duration" || f === "mcqNegative" || f === "natNegative" || f === "msqNegative") ?? [];
  return (
    <div>
      <h2>Paper-specific instructions</h2>
      <p>
        <b>Please read the following carefully.</b>
      </p>
      <p>
        {test.title}. This test has {questions.length} questions for a total of {total} marks, in {test.sections.length} section
        {test.sections.length > 1 ? "s" : ""}. Duration: {test.durationMinutes} minutes.
      </p>
      <table>
        <thead>
          <tr>
            <th>Section</th>
            <th>1-mark questions</th>
            <th>2-mark questions</th>
          </tr>
        </thead>
        <tbody>
          {test.sections.map((sec) => (
            <tr key={sec.code}>
              <td style={{ textAlign: "left" }}>{sec.name}</td>
              <td>{countBy(questions, sec.code, 1)}</td>
              <td>{countBy(questions, sec.code, 2)}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <p>Question types in this test: {types.join(", ")}.</p>
      {r ? (
        <p>
          Marking: a wrong MCQ answer costs {r.mcqNegativeText[1]} mark (1-mark questions) and {r.mcqNegativeText[2]} mark (2-mark questions)
          {types.includes("NAT") ? `; NAT questions: ${r.natNegative === 0 ? "no negative marking" : `−${r.natNegative}`}` : ""}
          {types.includes("MSQ") ? `; MSQ questions: ${r.msqNegative === 0 ? "no negative marking" : `−${r.msqNegative}`}` : ""}. Unattempted
          questions score zero.
        </p>
      ) : null}
      {test.mode === "year" ? <p>Questions are in the order of the official paper; the question number shown restarts at 1 in each section, as in the CBT.</p> : null}
      {fallback.length || test.warnings.length ? (
        <div className={s.notice}>
          <b>Data notes for this test</b>
          <ul style={{ margin: "4px 0 0 16px", padding: 0 }}>
            {fallback.length ? (
              <li>
                The source paper does not state its {fallback.map((f) => (f === "duration" ? "duration" : f === "mcqNegative" ? "MCQ penalty" : f === "natNegative" ? "NAT marking" : "MSQ marking")).join(", ")}; the GATE 2027 reference values are used and are unverified for this year.
              </li>
            ) : null}
            {test.warnings.filter((w) => !/does not state/.test(w)).map((w) => (
              <li key={w}>{w}</li>
            ))}
          </ul>
        </div>
      ) : null}
    </div>
  );
}

export function InstructionsScreen({
  page,
  candidateName,
  test,
  questions,
  rules,
  onNext,
  onPrevious,
  onBegin,
}: {
  page: 1 | 2;
  candidateName: string;
  test: TestDefinition;
  questions: Question[];
  rules: (q: Question) => EffectiveRules;
  onNext: () => void;
  onPrevious: () => void;
  onBegin: () => void;
}) {
  const [agreed, setAgreed] = useState(false);
  return (
    <div className={s.root}>
      <Header />
      <div className={s.body}>
        <div className={s.left}>
          <div className={s.instrTitleBar}>{page === 1 ? "Instructions" : "Other Important Instructions"}</div>
          <div className={s.instrBody}>{page === 1 ? <GeneralInstructions durationMinutes={test.durationMinutes} /> : <PaperInstructions test={test} questions={questions} rules={rules} />}</div>
          <div className={s.instrFoot}>
            {page === 2 ? (
              <label className={s.declaration}>
                <input type="checkbox" checked={agreed} onChange={(e) => setAgreed(e.target.checked)} />
                <span>
                  I have read and understood the instructions. I will take this practice test on my own, without help, notes or a physical calculator.
                </span>
              </label>
            ) : null}
            {page === 1 ? (
              <div className={s.instrButtons} style={{ justifyContent: "flex-end" }}>
                <button type="button" className={s.btn} onClick={onNext}>
                  Next &gt;
                </button>
              </div>
            ) : (
              <div className={s.instrButtons}>
                <button type="button" className={s.btn} onClick={onPrevious}>
                  &lt; Previous
                </button>
                <button type="button" className={`${s.btn} ${s.btnPrimary}`} disabled={!agreed} onClick={onBegin}>
                  I am ready to begin
                </button>
                <span style={{ width: 90 }} />
              </div>
            )}
          </div>
        </div>
        <aside className={s.right} style={{ alignItems: "center", paddingTop: 30, background: "#fff" }}>
          <Avatar className={s.photo} />
          <div className={s.candName} style={{ marginTop: 10 }}>
            {candidateName}
          </div>
        </aside>
      </div>
      <Footer />
    </div>
  );
}

export function LoginScreen({ candidateName, onSignIn }: { candidateName: string; onSignIn: () => void }) {
  return (
    <div className={s.root}>
      <div className={s.loginBand}>
        <div>
          <div>System Name :</div>
          <div className={s.bigYellow}>C001</div>
          <div style={{ fontSize: 11, maxWidth: 560 }}>This is a practice login. There is no account or password: click Sign In to continue.</div>
        </div>
        <div style={{ display: "flex", gap: 10 }}>
          <div style={{ textAlign: "right" }}>
            <div>Candidate Name :</div>
            <div className={s.yellow} style={{ fontSize: 22 }}>
              {candidateName}
            </div>
            <div style={{ marginTop: 8 }}>
              Subject : <span className={s.yellow}>Mining Engineering (MN)</span>
            </div>
          </div>
          <Avatar className={s.photo} />
        </div>
      </div>
      <div style={{ flex: 1 }}>
        <div className={s.loginCard}>
          <div className={s.loginCardHead}>Login</div>
          <div className={s.loginField}>
            <span aria-hidden="true" style={{ padding: "0 6px" }}>
              👤
            </span>
            <input value="11111" disabled aria-label="Candidate ID (pre-filled)" />
          </div>
          <div className={s.loginField}>
            <span aria-hidden="true" style={{ padding: "0 6px" }}>
              🔒
            </span>
            <input value="•••••" disabled aria-label="Password (not needed)" />
          </div>
          <button type="button" className={s.signIn} onClick={onSignIn} autoFocus>
            Sign In
          </button>
        </div>
      </div>
      <Footer />
    </div>
  );
}
