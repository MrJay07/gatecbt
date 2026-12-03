/**
 * Unary functions of the reference scientific calculator.
 * Display names and numeric behaviour were recorded from the reference mock
 * (see tests/fixtures/calculator-reference-traces.txt). Where the reference was not
 * observed, the choice is marked "unverified" and kept conservative.
 */
import { cx, type Cx, isReal, ln, sqrt as csqrt, div, mul } from "./complex";

export type Angle = "deg" | "rad";

export type UnaryKey =
  | "sin" | "cos" | "tan" | "asin" | "acos" | "atan"
  | "sinh" | "cosh" | "tanh" | "asinh" | "acosh" | "atanh"
  | "log2" | "ln" | "log" | "fact" | "ex" | "10x" | "x3" | "x2"
  | "sqrt" | "cbrt" | "abs" | "inv";

export class MathError extends Error {
  constructor() {
    super("Math Error");
  }
}

const D2R = Math.PI / 180;
const ZERO_SNAP = 1e-15;

/** Forward trig results within 1e-15 of an integer are snapped (reference shows tan 45° = 1, sin π = 0). */
function snap(v: number): number {
  const r = Math.round(v);
  return Math.abs(v - r) < ZERO_SNAP ? r : v;
}

export function unaryName(key: UnaryKey, angle: Angle): string {
  const a = angle === "deg" ? "d" : "r";
  switch (key) {
    case "sin":
    case "cos":
    case "tan":
    case "asin":
    case "acos":
    case "atan":
      return key + a;
    case "sinh":
    case "cosh":
    case "tanh":
      return key + a; // observed "sinhd" in Deg mode; "…r" in Rad mode is unverified
    case "asinh":
      return "sinh-1" + a;
    case "acosh":
      return "cosh-1" + a;
    case "atanh":
      return "tanh-1" + a;
    case "log2":
      return "logXbase2";
    case "ln":
      return "ln";
    case "log":
      return "log";
    case "fact":
      return "fact";
    case "ex":
      return "powe";
    case "10x":
      return "powten";
    case "x3":
      return "cube";
    case "x2":
      return "sqr";
    case "sqrt":
      return "sqrt";
    case "cbrt":
      return "cuberoot";
    case "abs":
      return "abs";
    case "inv":
      return "reciproc";
  }
}

// Lanczos approximation (g = 4.7421875, 15 terms), as used by common JS math libraries.
const LANCZOS = [
  0.99999999999999709182, 57.156235665862923517, -59.597960355475491248, 14.136097974741747174,
  -0.49191381609762019978, 0.33994649984811888699e-4, 0.46523628927048575665e-4, -0.98374475304879564677e-4,
  0.15808870322491248884e-3, -0.21026444172410488319e-3, 0.2174396181152126432e-3, -0.16431810653676389022e-3,
  0.84418223983852743293e-4, -0.2619083840158140867e-4, 0.36899182659531622704e-5,
];

function gamma(z: number): number {
  if (z < 0.5) return Math.PI / (Math.sin(Math.PI * z) * gamma(1 - z));
  const n = z - 1;
  let x = LANCZOS[0];
  for (let i = 1; i < LANCZOS.length; i++) x += LANCZOS[i] / (n + i);
  const t = n + 4.7421875 + 0.5;
  return Math.sqrt(2 * Math.PI) * Math.pow(t, n + 0.5) * Math.exp(-t) * x;
}

/** n! as the reference shows it: exact for integers ≤ 170, Infinity above, 0 for negatives, Γ(n+1) to 15 significant digits otherwise. */
export function factorial(n: number): number {
  if (Number.isNaN(n)) return NaN;
  if (n < 0) return 0; // observed: fact(-1) = 0; other negatives unverified
  if (Number.isInteger(n)) {
    if (n > 170) return Infinity;
    let r = 1;
    for (let i = 2; i <= n; i++) r *= i;
    return r;
  }
  const g = gamma(n + 1);
  return Number.isFinite(g) ? Number(g.toPrecision(15)) : g;
}

function realOnly(z: Cx): number {
  if (!isReal(z)) throw new MathError(); // complex arguments to these functions: unverified, treated as error
  return z.re;
}

export function applyUnary(key: UnaryKey, z: Cx, angle: Angle): Cx {
  switch (key) {
    case "sin": {
      const x = realOnly(z);
      return cx(snap(Math.sin(angle === "deg" ? x * D2R : x)));
    }
    case "cos": {
      const x = realOnly(z);
      return cx(snap(Math.cos(angle === "deg" ? x * D2R : x)));
    }
    case "tan": {
      const x = realOnly(z);
      const r = angle === "deg" ? x * D2R : x;
      if (Math.abs(Math.cos(r)) < ZERO_SNAP) throw new MathError(); // observed: tand(90), tand(270)
      return cx(snap(Math.tan(r)));
    }
    case "asin": {
      const x = realOnly(z);
      if (Math.abs(x) <= 1) return cx(angle === "deg" ? (Math.asin(x) * 180) / Math.PI : Math.asin(x));
      const s = Math.sign(x);
      const re = (s * Math.PI) / 2;
      const im = -s * Math.acosh(Math.abs(x));
      // observed: asind(2) = (90 - 1.3169578969248166i) — only the real part is converted to degrees
      return cx(angle === "deg" ? (re * 180) / Math.PI : re, im);
    }
    case "acos": {
      const x = realOnly(z);
      if (Math.abs(x) <= 1) return cx(angle === "deg" ? (Math.acos(x) * 180) / Math.PI : Math.acos(x));
      const re = x > 1 ? 0 : Math.PI;
      const im = x > 1 ? Math.acosh(x) : -Math.acosh(-x);
      // observed: acosd(2) = (75.4561292902169i) — both parts converted to degrees
      return angle === "deg" ? cx((re * 180) / Math.PI, (im * 180) / Math.PI) : cx(re, im);
    }
    case "atan": {
      const x = realOnly(z);
      return cx(angle === "deg" ? (Math.atan(x) * 180) / Math.PI : Math.atan(x));
    }
    case "sinh":
      return cx(Math.sinh(realOnly(z)));
    case "cosh":
      return cx(Math.cosh(realOnly(z)));
    case "tanh":
      return cx(Math.tanh(realOnly(z)));
    case "asinh":
      return cx(Math.asinh(realOnly(z)));
    case "acosh": {
      const x = realOnly(z);
      if (x >= 1) return cx(Math.acosh(x));
      if (x >= -1) return cx(0, Math.atan2(Math.sqrt(1 - x * x), x)); // observed: acosh(0.5) = (1.0471975511965976i)
      return cx(Math.acosh(-x), Math.PI);
    }
    case "atanh": {
      const x = realOnly(z);
      if (Math.abs(x) < 1) return cx(Math.log((1 + x) / Math.sqrt(1 - x * x))); // matches observed 0.5493061443340549
      if (x === 1) return cx(Infinity);
      if (x === -1) return cx(-Infinity);
      // observed: atanh(2) = (0.5493061443340549 - 1.5707963267948966i)
      return cx(Math.log(Math.abs(1 + x) / Math.sqrt(x * x - 1)), 1 + x > 0 ? -Math.PI / 2 : Math.PI / 2);
    }
    case "log2": {
      if (isReal(z) && z.re >= 0) return cx(Math.log2(z.re));
      return div(ln(z), cx(Math.LN2));
    }
    case "ln":
      return ln(z);
    case "log": {
      if (isReal(z) && z.re >= 0) return cx(Math.log10(z.re));
      if (isReal(z)) return cx(Math.log10(-z.re), Math.PI / Math.LN10);
      return div(ln(z), cx(Math.LN10));
    }
    case "fact":
      return cx(factorial(realOnly(z)));
    case "ex":
      return cx(Math.exp(realOnly(z)));
    case "10x":
      return cx(Math.pow(10, realOnly(z)));
    case "x3":
      return isReal(z) ? cx(Math.pow(z.re, 3)) : mul(mul(z, z), z);
    case "x2":
      return isReal(z) ? cx(z.re * z.re) : mul(z, z);
    case "sqrt":
      return csqrt(z);
    case "cbrt":
      return cx(Math.cbrt(realOnly(z)));
    case "abs":
      return cx(isReal(z) ? Math.abs(z.re) : Math.hypot(z.re, z.im));
    case "inv":
      return div(cx(1), z);
  }
}
