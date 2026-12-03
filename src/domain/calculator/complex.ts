/**
 * Minimal complex-number support for the CBT calculator.
 * Real results always go through plain JavaScript arithmetic so their digits match the
 * reference calculator exactly; complex arithmetic only kicks in when an imaginary part exists.
 */
export interface Cx {
  re: number;
  im: number;
}

export const cx = (re: number, im = 0): Cx => ({ re, im });
export const isReal = (z: Cx): boolean => z.im === 0;

export function add(a: Cx, b: Cx): Cx {
  return isReal(a) && isReal(b) ? cx(a.re + b.re) : cx(a.re + b.re, a.im + b.im);
}

export function sub(a: Cx, b: Cx): Cx {
  return isReal(a) && isReal(b) ? cx(a.re - b.re) : cx(a.re - b.re, a.im - b.im);
}

export function mul(a: Cx, b: Cx): Cx {
  if (isReal(a) && isReal(b)) return cx(a.re * b.re);
  return cx(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re);
}

export function div(a: Cx, b: Cx): Cx {
  if (isReal(a) && isReal(b)) return cx(a.re / b.re);
  const d = b.re * b.re + b.im * b.im;
  return cx((a.re * b.re + a.im * b.im) / d, (a.im * b.re - a.re * b.im) / d);
}

export function abs(z: Cx): number {
  return isReal(z) ? Math.abs(z.re) : Math.hypot(z.re, z.im);
}

export function arg(z: Cx): number {
  return Math.atan2(z.im, z.re);
}

/** Principal natural logarithm. */
export function ln(z: Cx): Cx {
  if (isReal(z)) {
    if (z.re > 0) return cx(Math.log(z.re));
    if (z.re === 0) return cx(-Infinity);
    return cx(Math.log(-z.re), Math.PI);
  }
  return cx(Math.log(abs(z)), arg(z));
}

export function exp(z: Cx): Cx {
  if (isReal(z)) return cx(Math.exp(z.re));
  const m = Math.exp(z.re);
  return cx(m * Math.cos(z.im), m * Math.sin(z.im));
}

export function sqrt(z: Cx): Cx {
  if (isReal(z)) return z.re >= 0 ? cx(Math.sqrt(z.re)) : cx(0, Math.sqrt(-z.re));
  const r = abs(z);
  const re = Math.sqrt((r + z.re) / 2);
  const im = Math.sign(z.im) * Math.sqrt((r - z.re) / 2);
  return cx(re, im);
}

export function pow(a: Cx, b: Cx): Cx {
  if (isReal(a) && isReal(b)) {
    const r = Math.pow(a.re, b.re);
    if (!Number.isNaN(r) || Number.isNaN(a.re) || Number.isNaN(b.re)) return cx(r);
    // negative base with fractional exponent → principal complex value
  }
  if (a.re === 0 && a.im === 0) return cx(0);
  return exp(mul(b, ln(a)));
}
