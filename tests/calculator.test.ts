import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { type CalcKey, initialCalc, press, setAngle, view } from "@/domain/calculator/engine";
import { factorial } from "@/domain/calculator/functions";

interface Step {
  key: CalcKey;
  expression?: string;
  output?: string;
}
interface Trace {
  line: number;
  title: string;
  angle: "deg" | "rad";
  steps: Step[];
}

/** Parse the traces recorded on the reference calculator (see the fixture header for the format). */
function loadTraces(): Trace[] {
  const raw = readFileSync(new URL("./fixtures/calculator-reference-traces.txt", import.meta.url), "utf8");
  const traces: Trace[] = [];
  raw.split(/\r?\n/).forEach((text, idx) => {
    if (!text.trim() || text.startsWith("#") || text.startsWith("!")) return;
    const [left, right] = text.split("  ::  ");
    const angle = left.includes("(rad)") ? "rad" : "deg";
    const steps = right.split(" | ").map((part): Step => {
      const m = /^(\S+) → (?:\?|\[(.*)\] \[(.*)\])$/.exec(part.trim());
      if (!m) throw new Error(`Bad step "${part}" on line ${idx + 1}`);
      return m[2] === undefined ? { key: m[1] as CalcKey } : { key: m[1] as CalcKey, expression: m[2], output: m[3] };
    });
    traces.push({ line: idx + 1, title: left.trim(), angle, steps });
  });
  return traces;
}

const traces = loadTraces();

describe("calculator reproduces every recorded reference trace", () => {
  it("loads a meaningful number of traces", () => {
    expect(traces.length).toBeGreaterThan(100);
  });

  for (const tr of traces) {
    it(`line ${tr.line}: ${tr.title}`, () => {
      let s = setAngle(initialCalc(), tr.angle);
      // memory persists across C on the reference; every memory trace starts with MS, so a fresh state is equivalent
      tr.steps.forEach((step, i) => {
        s = press(s, step.key);
        if (step.output === undefined) return;
        const v = view(s);
        expect({ step: i + 1, key: step.key, expression: v.expression, output: v.output }).toEqual({
          step: i + 1,
          key: step.key,
          expression: step.expression,
          output: step.output,
        });
      });
    });
  }
});

describe("calculator details", () => {
  it("keeps memory through C and shows the M indicator only when memory is non-zero", () => {
    let s = initialCalc();
    for (const k of ["9", "MS", "C"] as CalcKey[]) s = press(s, k);
    expect(view(s).memory).toBe(true);
    s = press(s, "MC");
    expect(view(s).memory).toBe(false);
  });

  it("factorial: exact integers, Infinity above 170, 0 for negatives, gamma for fractions", () => {
    expect(factorial(0)).toBe(1);
    expect(factorial(20)).toBe(2432902008176640000);
    expect(factorial(170)).toBeGreaterThan(1e306);
    expect(factorial(171)).toBe(Infinity);
    expect(factorial(-1)).toBe(0);
    expect(factorial(4.5)).toBe(52.3427777845535);
  });

  it("C clears an error lock", () => {
    let s = initialCalc();
    for (const k of ["9", "0", "tan"] as CalcKey[]) s = press(s, k);
    expect(view(s).output).toBe("Math Error");
    s = press(s, "5");
    expect(view(s).output).toBe("Math Error");
    s = press(s, "C");
    s = press(s, "5");
    expect(view(s)).toMatchObject({ expression: "", output: "5" });
  });
});
