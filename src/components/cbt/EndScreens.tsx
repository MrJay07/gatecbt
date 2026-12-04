"use client";

import { type AttemptState, sectionSummaries } from "@/domain/attempt";
import { Avatar, Footer, Header, SubHeader } from "./parts";
import s from "./cbt.module.css";

function Shell({ title, candidateName, children }: { title: string; candidateName: string; children: React.ReactNode }) {
  return (
    <div className={s.root}>
      <Header />
      <SubHeader title={title} />
      <div className={s.body}>
        <div className={s.left}>
          <div className={s.centerPage}>{children}</div>
        </div>
        <aside className={`${s.right} ${s.sideInfo}`}>
          <div className={s.candidate}>
            <Avatar className={s.photo} />
            <div className={s.candName}>{candidateName}</div>
          </div>
        </aside>
      </div>
      <Footer />
    </div>
  );
}

export function SummaryScreen({ title, candidateName, state, onYes, onNo }: { title: string; candidateName: string; state: AttemptState; onYes: () => void; onNo: () => void }) {
  const rows = sectionSummaries(state);
  return (
    <Shell title={title} candidateName={candidateName}>
      <div className={s.summaryTitle}>Exam Summary</div>
      <table className={s.summaryTable}>
        <thead>
          <tr>
            <th>Section Name</th>
            <th>No. of Questions</th>
            <th>Answered</th>
            <th>Not Answered</th>
            <th>Marked for Review</th>
            <th>Answered &amp; Marked for Review (will also be evaluated)</th>
            <th>Not Visited</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((r) => (
            <tr key={r.code}>
              <td>{r.name}</td>
              <td>{r.total}</td>
              <td>{r.answered}</td>
              <td>{r.notAnswered}</td>
              <td>{r.marked}</td>
              <td>{r.answeredMarked}</td>
              <td>{r.notVisited}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <div className={s.confirmFoot}>
        <div>Are you sure you want to submit this test? Click &apos;Yes&apos; to proceed; click &apos;No&apos; to go back.</div>
        <div>Once the test is submitted, you cannot revisit and edit your responses.</div>
        <button type="button" className={s.btn} onClick={onYes} autoFocus>
          Yes
        </button>
        <button type="button" className={s.btn} onClick={onNo}>
          No
        </button>
      </div>
    </Shell>
  );
}

export function ConfirmScreen({ title, candidateName, onOk, onCancel }: { title: string; candidateName: string; onOk: () => void; onCancel: () => void }) {
  return (
    <Shell title={title} candidateName={candidateName}>
      <div style={{ margin: "auto", textAlign: "center", fontSize: 12 }}>
        <div>Your test is about to be submitted. Click &apos;OK&apos; to proceed.</div>
        <div>Are you sure you want to submit the test?</div>
        <div style={{ marginTop: 18 }}>
          <button type="button" className={s.btn} style={{ minWidth: 58, marginRight: 18 }} onClick={onOk} autoFocus>
            OK
          </button>
          <button type="button" className={s.btn} style={{ minWidth: 58 }} onClick={onCancel}>
            Cancel
          </button>
        </div>
      </div>
    </Shell>
  );
}

export function CompletedScreen({ title, candidateName, timeUp, onExit }: { title: string; candidateName: string; timeUp: boolean; onExit: () => void }) {
  return (
    <Shell title={title} candidateName={candidateName}>
      <div className={s.completedBox}>
        {timeUp ? <p style={{ marginTop: 0 }}>Time is up. Your saved responses have been submitted automatically.</p> : null}
        <p>You have now successfully completed the test.</p>
        <p>Click the button below to exit and see your result.</p>
        <button type="button" className={`${s.btn} ${s.btnPrimary}`} style={{ marginTop: 18 }} onClick={onExit} autoFocus>
          Exit Exam
        </button>
      </div>
    </Shell>
  );
}
