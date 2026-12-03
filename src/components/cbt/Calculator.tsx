"use client";

import { type CSSProperties, type ReactNode, useRef, useState } from "react";
import { type Angle, type CalcKey, type CalcState, initialCalc, press, setAngle, view } from "@/domain/calculator/engine";
import c from "./calculator.module.css";

type Cell = { key: CalcKey; label: ReactNode; col: number; row: number; span?: number; rows?: number; tone?: "red" | "green"; title: string };

const sup = (base: string, exp: string) => (
  <>
    {base}
    <sup>{exp}</sup>
  </>
);
const sub = (base: string, s: string, rest = "") => (
  <>
    {base}
    <sub>{s}</sub>
    {rest}
  </>
);

/** Button grid recorded from the reference calculator (11 columns × 6 rows, "=" spans two rows). */
const CELLS: Cell[] = [
  { key: "mod", label: "mod", col: 1, row: 1, title: "Modulus (remainder)" },
  { key: "MC", label: "MC", col: 7, row: 1, title: "Memory clear" },
  { key: "MR", label: "MR", col: 8, row: 1, title: "Memory recall" },
  { key: "MS", label: "MS", col: 9, row: 1, title: "Memory store" },
  { key: "M+", label: "M+", col: 10, row: 1, title: "Add to memory" },
  { key: "M-", label: "M-", col: 11, row: 1, title: "Subtract from memory" },

  { key: "sinh", label: "sinh", col: 1, row: 2, title: "Hyperbolic sine" },
  { key: "cosh", label: "cosh", col: 2, row: 2, title: "Hyperbolic cosine" },
  { key: "tanh", label: "tanh", col: 3, row: 2, title: "Hyperbolic tangent" },
  { key: "EXP", label: "Exp", col: 4, row: 2, title: "Exponent (×10 to the power)" },
  { key: "(", label: "(", col: 5, row: 2, title: "Open bracket" },
  { key: ")", label: ")", col: 6, row: 2, title: "Close bracket" },
  { key: "BS", label: "←", col: 7, row: 2, span: 2, tone: "red", title: "Backspace" },
  { key: "C", label: "C", col: 9, row: 2, tone: "red", title: "Clear" },
  { key: "+/-", label: "+/-", col: 10, row: 2, tone: "red", title: "Change sign" },
  { key: "sqrt", label: "sqrt", col: 11, row: 2, title: "Square root" },

  { key: "asinh", label: sup("sinh", "-1"), col: 1, row: 3, title: "Inverse hyperbolic sine" },
  { key: "acosh", label: sup("cosh", "-1"), col: 2, row: 3, title: "Inverse hyperbolic cosine" },
  { key: "atanh", label: sup("tanh", "-1"), col: 3, row: 3, title: "Inverse hyperbolic tangent" },
  { key: "log2", label: sub("log", "2", "x"), col: 4, row: 3, title: "Log base 2" },
  { key: "ln", label: "ln", col: 5, row: 3, title: "Natural log" },
  { key: "log", label: "log", col: 6, row: 3, title: "Log base 10" },
  { key: "7", label: "7", col: 7, row: 3, title: "7" },
  { key: "8", label: "8", col: 8, row: 3, title: "8" },
  { key: "9", label: "9", col: 9, row: 3, title: "9" },
  { key: "/", label: "/", col: 10, row: 3, title: "Divide" },
  { key: "%", label: "%", col: 11, row: 3, title: "Percent (x% of y)" },

  { key: "pi", label: "π", col: 1, row: 4, title: "Pi" },
  { key: "e", label: "e", col: 2, row: 4, title: "Euler's number" },
  { key: "fact", label: "n!", col: 3, row: 4, title: "Factorial" },
  { key: "logyx", label: sub("log", "y", "x"), col: 4, row: 4, title: "Log of x to base y" },
  { key: "ex", label: sup("e", "x"), col: 5, row: 4, title: "e to the power x" },
  { key: "10x", label: sup("10", "x"), col: 6, row: 4, title: "10 to the power x" },
  { key: "4", label: "4", col: 7, row: 4, title: "4" },
  { key: "5", label: "5", col: 8, row: 4, title: "5" },
  { key: "6", label: "6", col: 9, row: 4, title: "6" },
  { key: "*", label: "*", col: 10, row: 4, title: "Multiply" },
  { key: "inv", label: "1/x", col: 11, row: 4, title: "Reciprocal" },

  { key: "sin", label: "sin", col: 1, row: 5, title: "Sine" },
  { key: "cos", label: "cos", col: 2, row: 5, title: "Cosine" },
  { key: "tan", label: "tan", col: 3, row: 5, title: "Tangent" },
  { key: "xy", label: sup("x", "y"), col: 4, row: 5, title: "x to the power y" },
  { key: "x3", label: sup("x", "3"), col: 5, row: 5, title: "Cube" },
  { key: "x2", label: sup("x", "2"), col: 6, row: 5, title: "Square" },
  { key: "1", label: "1", col: 7, row: 5, title: "1" },
  { key: "2", label: "2", col: 8, row: 5, title: "2" },
  { key: "3", label: "3", col: 9, row: 5, title: "3" },
  { key: "-", label: "-", col: 10, row: 5, title: "Subtract" },
  { key: "=", label: "=", col: 11, row: 5, rows: 2, tone: "green", title: "Equals" },

  { key: "asin", label: sup("sin", "-1"), col: 1, row: 6, title: "Inverse sine" },
  { key: "acos", label: sup("cos", "-1"), col: 2, row: 6, title: "Inverse cosine" },
  { key: "atan", label: sup("tan", "-1"), col: 3, row: 6, title: "Inverse tangent" },
  { key: "yroot", label: <>{<sup>y</sup>}√x</>, col: 4, row: 6, title: "y-th root of x" },
  { key: "cbrt", label: "∛", col: 5, row: 6, title: "Cube root" },
  { key: "abs", label: "|x|", col: 6, row: 6, title: "Absolute value" },
  { key: "0", label: "0", col: 7, row: 6, span: 2, title: "0" },
  { key: ".", label: ".", col: 9, row: 6, title: "Decimal point" },
  { key: "+", label: "+", col: 10, row: 6, title: "Add" },
];

function Help() {
  return (
    <div className={c.help}>
      <h3>Calculator Instructions</h3>
      <p>
        Works like the scientific calculator in the GATE online exam: basic arithmetic with bracket and operator precedence, roots, powers,
        logarithms, trigonometric and hyperbolic functions, factorial and memory. Results that are not real numbers are shown in complex form.
      </p>
      <p>
        <b>Tips</b>
      </p>
      <ul>
        <li>Press C before starting a new calculation.</li>
        <li>Use brackets to group terms; unclosed brackets are closed when you press =.</li>
        <li>Choose Deg or Rad before using trigonometric functions. Deg is the default.</li>
        <li>Functions such as sqrt, log or sin act on the number currently shown.</li>
        <li>M+ adds the shown value to memory, M- subtracts it, MR recalls it, MS stores it and MC clears it. An M appears while memory holds a value.</li>
      </ul>
      <p>
        <b>Limits</b>
      </p>
      <ul>
        <li>Operate it with the mouse (or Tab and Enter); typing digits on the keyboard does not enter them.</li>
        <li>Numbers you enter are limited to 9 characters.</li>
        <li>Very large or undefined results show as (Infinity), NaN or Math Error. Press C to continue.</li>
      </ul>
    </div>
  );
}

export function Calculator({ onClose }: { onClose: () => void }) {
  const [calc, setCalc] = useState<CalcState>(() => initialCalc());
  const [help, setHelp] = useState(false);
  const [min, setMin] = useState(false);
  const [pos, setPos] = useState<{ x: number; y: number }>(() => ({
    x: typeof window === "undefined" ? 400 : Math.max(8, window.innerWidth - 250 - 520),
    y: 130,
  }));
  const drag = useRef<{ dx: number; dy: number } | null>(null);
  const v = view(calc);
  const hit = (k: CalcKey) => setCalc((st) => press(st, k));
  const angle = (a: Angle) => setCalc((st) => setAngle(st, a));

  return (
    <div className={c.window} style={{ left: pos.x, top: pos.y } as CSSProperties} role="dialog" aria-label="Scientific Calculator">
      <div
        className={c.titleBar}
        onPointerDown={(e) => {
          if ((e.target as HTMLElement).closest("button")) return;
          drag.current = { dx: e.clientX - pos.x, dy: e.clientY - pos.y };
          (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId);
        }}
        onPointerMove={(e) => {
          if (!drag.current) return;
          const x = Math.min(Math.max(0, e.clientX - drag.current.dx), window.innerWidth - 120);
          const y = Math.min(Math.max(0, e.clientY - drag.current.dy), window.innerHeight - 40);
          setPos({ x, y });
        }}
        onPointerUp={() => (drag.current = null)}
      >
        <span>Scientific Calculator</span>
        <span className={c.titleBtns}>
          <button type="button" className={c.helpBtn} onClick={() => setHelp((h) => !h)}>
            {help ? "Back" : "Help"}
          </button>
          <button type="button" className={c.iconBtn} aria-label={min ? "Restore calculator" : "Minimise calculator"} onClick={() => setMin((m) => !m)}>
            {min ? "▢" : "_"}
          </button>
          <button type="button" className={c.iconBtn} aria-label="Close calculator" onClick={onClose}>
            ✕
          </button>
        </span>
      </div>
      {min ? null : help ? (
        <Help />
      ) : (
        <div className={c.pad}>
          <input className={c.display} readOnly value={v.expression} aria-label="Expression" tabIndex={-1} />
          <input className={c.display} readOnly value={v.output} aria-label="Result" aria-live="polite" tabIndex={-1} />
          <div className={c.memory} aria-label={v.memory ? "Memory holds a value" : undefined}>
            {v.memory ? "M" : " "}
          </div>
          <div className={c.grid}>
            <div className={c.angle} style={{ gridColumn: "2 / span 2", gridRow: 1 }}>
              <label>
                <input type="radio" name="angle" checked={v.angle === "deg"} onChange={() => angle("deg")} />
                Deg
              </label>
              <label>
                <input type="radio" name="angle" checked={v.angle === "rad"} onChange={() => angle("rad")} />
                Rad
              </label>
            </div>
            {CELLS.map((cell) => (
              <button
                key={cell.key}
                type="button"
                title={cell.title}
                className={`${c.key} ${cell.tone === "red" ? c.red : ""} ${cell.tone === "green" ? c.green : ""}`}
                style={{ gridColumn: `${cell.col} / span ${cell.span ?? 1}`, gridRow: `${cell.row} / span ${cell.rows ?? 1}` }}
                onClick={() => hit(cell.key)}
              >
                {cell.label}
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
