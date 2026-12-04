"use client";

import { useRef } from "react";
import { isAllowedNatChar, type NatKey, natKeypad } from "@/domain/nat";
import type { OptionLetter, Question } from "@/domain/schema";
import type { Response } from "@/domain/scoring";
import s from "./cbt.module.css";

const LETTERS: OptionLetter[] = ["A", "B", "C", "D"];

/** The original snapshot (at its printed size) with the answer controls below, as in the reference. */
export function Snapshot({ q }: { q: Question }) {
  return (
    <>
      {q.snapshot.map((img) => (
        // eslint-disable-next-line @next/next/no-img-element -- exact source crops; no resizing pipeline wanted
        <img
          key={img.src}
          src={img.src}
          alt={`Question as printed in the GATE ${q.year} paper (page ${img.page})`}
          className={s.snapshot}
          width={img.width ? Math.round((img.width * 96) / img.dpi) : undefined}
          height={img.height ? Math.round((img.height * 96) / img.dpi) : undefined}
          draggable={false}
          loading="lazy"
        />
      ))}
      {q.snapshot.length === 0 ? <p>The original snapshot for this question is not available yet.</p> : null}
    </>
  );
}

function NatAnswer({ value, onChange }: { value: string; onChange: (text: string) => void }) {
  const input = useRef<HTMLInputElement>(null);
  const press = (key: NatKey) => {
    const el = input.current;
    const caret = el?.selectionStart ?? value.length;
    const next = natKeypad({ text: value, caret }, key);
    onChange(next.text);
    requestAnimationFrame(() => {
      if (el) {
        el.focus();
        el.setSelectionRange(next.caret, next.caret);
      }
    });
  };
  const keys: (NatKey | null)[] = ["7", "8", "9", "4", "5", "6", "1", "2", "3", "0", ".", "-"];
  return (
    <div className={s.natBox}>
      <input
        ref={input}
        className={s.natInput}
        value={value}
        inputMode="decimal"
        aria-label="Numerical answer"
        autoComplete="off"
        onChange={(e) => onChange(e.target.value.replace(/[^0-9.-]/g, ""))}
        onKeyDown={(e) => {
          if (e.key.length === 1 && !e.ctrlKey && !e.metaKey && !isAllowedNatChar(e.key)) e.preventDefault();
        }}
      />
      <div className={s.natPad} role="group" aria-label="Numeric keypad">
        <button type="button" className={`${s.natKey} ${s.natWide}`} onClick={() => press("Backspace")}>
          Backspace
        </button>
        {keys.map((k) => (
          <button key={k} type="button" className={s.natKey} onClick={() => press(k!)}>
            {k}
          </button>
        ))}
        <button type="button" className={s.natKey} aria-label="Move left" onClick={() => press("Left")}>
          ←
        </button>
        <button type="button" className={s.natKey} aria-label="Move right" onClick={() => press("Right")}>
          →
        </button>
        <span />
        <button type="button" className={`${s.natKey} ${s.natWide}`} onClick={() => press("ClearAll")}>
          Clear All
        </button>
      </div>
    </div>
  );
}

export function AnswerControls({
  q,
  draft,
  onSelect,
  onNat,
}: {
  q: Question;
  draft: Response | null;
  onSelect: (letter: OptionLetter) => void;
  onNat: (text: string) => void;
}) {
  if (q.type === "NAT") return <NatAnswer value={draft?.kind === "nat" ? draft.text : ""} onChange={onNat} />;
  const count = q.optionsCount > 0 ? Math.min(q.optionsCount, 4) : 4;
  const letters = LETTERS.slice(0, count);
  if (q.type === "MSQ") {
    const chosen = draft?.kind === "options" ? draft.values : [];
    return (
      <fieldset className={s.options} style={{ border: 0, padding: 0 }}>
        <legend className="sr-only">Select one or more options</legend>
        {letters.map((l) => (
          <label key={l} className={s.optionRow}>
            <input type="checkbox" aria-label={`Option ${l}`} checked={chosen.includes(l)} onChange={() => onSelect(l)} /> ({l})
          </label>
        ))}
      </fieldset>
    );
  }
  const chosen = draft?.kind === "option" ? draft.value : null;
  return (
    <fieldset className={s.options} style={{ border: 0, padding: 0 }}>
      <legend className="sr-only">Select one option</legend>
      {letters.map((l) => (
        <label key={l} className={s.optionRow}>
          <input
            type="radio"
            aria-label={`Option ${l}`}
            name={`ans-${q.id}`}
            checked={chosen === l}
            onChange={() => onSelect(l)}
            onClick={() => {
              // reference: clicking the chosen option again deselects it
              if (chosen === l) onSelect(l);
            }}
          />{" "}
          ({l})
        </label>
      ))}
    </fieldset>
  );
}
