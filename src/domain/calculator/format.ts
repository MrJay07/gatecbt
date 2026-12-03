import type { Cx } from "./complex";

/** Real number as the reference prints it: raw JS digits, (Infinity)/(-Infinity) in parentheses, NaN bare. */
export function fmtNumber(v: number): string {
  if (Number.isNaN(v)) return "NaN";
  if (v === Infinity) return "(Infinity)";
  if (v === -Infinity) return "(-Infinity)";
  return String(v);
}

function fmtComplex(z: Cx): string {
  const imMag = Math.abs(z.im);
  const imStr = imMag === 1 ? "i" : `${String(imMag)}i`;
  if (z.re === 0) return `(${z.im < 0 ? "-" : ""}${imStr})`;
  return `(${String(z.re)} ${z.im < 0 ? "-" : "+"} ${imStr})`;
}

/** Used for unary results, intermediate values after an operator, constants and MR. */
export function fmtPlain(z: Cx): string {
  return z.im !== 0 ? fmtComplex(z) : fmtNumber(z.re);
}

/** Used for "=" results, closed brackets and +/-: negative reals are wrapped as "(-3)". */
export function fmtParen(z: Cx): string {
  if (z.im === 0 && Number.isFinite(z.re) && z.re < 0) return `(${String(z.re)})`;
  return fmtPlain(z);
}
