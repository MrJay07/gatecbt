/**
 * Behavioural clone of the reference CBT "Scientific Calculator".
 *
 * Every rule here is derived from sequences recorded on the reference mock
 * (tests/fixtures/calculator-reference-traces.txt); the golden test replays all of them.
 * Behaviour that was NOT observed is marked "unverified" and kept minimal.
 */
import { add, cx, type Cx, div, isReal, ln, mul, pow, sub } from "./complex";
import { applyUnary, type Angle, MathError, type UnaryKey, unaryName } from "./functions";
import { fmtNumber, fmtParen, fmtPlain } from "./format";

export type Digit = "0" | "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9";
export type BinaryKey = "+" | "-" | "*" | "/" | "xy" | "%" | "mod" | "yroot" | "logyx" | "EXP";
export type MemoryKey = "MC" | "MR" | "MS" | "M+" | "M-";
export type CalcKey = Digit | "." | BinaryKey | UnaryKey | MemoryKey | "=" | "C" | "BS" | "(" | ")" | "+/-" | "pi" | "e";
export type { Angle, UnaryKey };

type Op = "+" | "-" | "*" | "/" | "^" | "%" | "mod" | "yroot" | "logy" | "E";

const OP_OF: Record<BinaryKey, Op> = {
  "+": "+", "-": "-", "*": "*", "/": "/", xy: "^", "%": "%", mod: "mod", yroot: "yroot", logyx: "logy", EXP: "E",
};
const OP_DISP: Record<Op, string> = {
  "+": "+", "-": "-", "*": "*", "/": "/", "^": "^", "%": "%", mod: "mod", yroot: "yroot", logy: "logxBasey", E: "e",
};
const PREC: Record<Op, number> = { "+": 1, "-": 1, "*": 2, "/": 2, "%": 2, mod: 2, "^": 3, yroot: 3, logy: 3, E: 4 };
const RIGHT_ASSOC: Partial<Record<Op, true>> = { "^": true, yroot: true, logy: true }; // observed: 2^3^2 = 512

type Tok = { t: "num"; disp: string; val: Cx } | { t: "op"; op: Op } | { t: "lp" } | { t: "rp" };

type Operand =
  | { kind: "none" }
  /** Number being typed. `shown` reproduces the quirk where digits typed after π/e are appended to the constant on screen. */
  | { kind: "entry"; text: string; neg: boolean; shown?: string }
  | { kind: "value"; origin: "const" | "unary" | "result" | "negated" | "memory"; val: Cx; disp: string }
  | { kind: "group"; val: Cx };

export interface CalcState {
  tokens: Tok[];
  operand: Operand;
  out: string;
  outVal: Cx;
  /** Expression line frozen after "=" (null → render from tokens). */
  expr: string | null;
  mode: "normal" | "afterEq" | "lockInf" | "error";
  angle: Angle;
  memory: number;
}

export interface CalcView {
  expression: string;
  output: string;
  memory: boolean;
  angle: Angle;
}

const MAX_ENTRY = 9; // observed: "123456789" and "1.2345678" stop accepting characters

export function initialCalc(angle: Angle = "deg"): CalcState {
  return { tokens: [], operand: { kind: "none" }, out: "0", outVal: cx(0), expr: null, mode: "normal", angle, memory: 0 };
}

export function setAngle(s: CalcState, angle: Angle): CalcState {
  return { ...s, angle };
}

function renderTokens(tokens: Tok[]): string {
  let out = "";
  tokens.forEach((tk, i) => {
    if (tk.t === "num") out += tk.disp;
    else if (tk.t === "lp") out += "(";
    else if (tk.t === "rp") out += ")";
    else if (tk.op === "E") out += i === tokens.length - 1 ? "e+0" : "e";
    else out += OP_DISP[tk.op];
  });
  return out;
}

export function view(s: CalcState): CalcView {
  const pending = s.operand.kind === "value" && s.operand.origin === "unary" ? s.operand.disp : "";
  return {
    expression: s.expr ?? renderTokens(s.tokens) + pending,
    output: s.out,
    memory: s.memory !== 0,
    angle: s.angle,
  };
}

// ---------- evaluation ----------

function applyOp(op: Op, a: Cx, b: Cx): Cx {
  switch (op) {
    case "+": return add(a, b);
    case "-": return sub(a, b);
    case "*": return mul(a, b);
    case "/": return div(a, b);
    case "^": return pow(a, b);
    case "%": return isReal(a) && isReal(b) ? cx((a.re * b.re) / 100) : div(mul(a, b), cx(100)); // observed: 50%2 = 1, 200+10%210 = 221
    case "mod": return cx(a.re % b.re);
    case "yroot": return pow(a, div(cx(1), b));
    case "logy": return div(ln(a), ln(b));
    case "E": return cx(Number(`${a.re}e${b.re}`));
  }
}

function evaluate(tokens: Tok[]): Cx {
  const output: (Cx | Op)[] = [];
  const stack: (Op | "(")[] = [];
  let expectOperand = true;
  for (const tk of tokens) {
    if (tk.t === "num") {
      output.push(tk.val);
      expectOperand = false;
    } else if (tk.t === "lp") {
      stack.push("(");
      expectOperand = true;
    } else if (tk.t === "rp") {
      if (expectOperand) output.push(cx(0));
      while (stack.length && stack[stack.length - 1] !== "(") output.push(stack.pop() as Op);
      stack.pop();
      expectOperand = false;
    } else {
      if (expectOperand) output.push(cx(0));
      const p = PREC[tk.op];
      while (stack.length) {
        const top = stack[stack.length - 1];
        if (top === "(") break;
        const tp = PREC[top];
        if (tp > p || (tp === p && !RIGHT_ASSOC[tk.op])) output.push(stack.pop() as Op);
        else break;
      }
      stack.push(tk.op);
      expectOperand = true;
    }
  }
  if (expectOperand && tokens.length) output.push(cx(0));
  while (stack.length) {
    const op = stack.pop()!;
    if (op !== "(") output.push(op);
  }
  const st: Cx[] = [];
  for (const item of output) {
    if (typeof item === "string") {
      const b = st.pop() ?? cx(0);
      const a = st.pop() ?? cx(0);
      st.push(applyOp(item, a, b));
    } else st.push(item);
  }
  return st.pop() ?? cx(0);
}

function openParenIndex(tokens: Tok[]): number {
  let depth = 0;
  for (let i = tokens.length - 1; i >= 0; i--) {
    const t = tokens[i].t;
    if (t === "rp") depth++;
    else if (t === "lp") {
      if (depth === 0) return i;
      depth--;
    }
  }
  return -1;
}

function matchingOpen(tokens: Tok[], closeIdx: number): number {
  let depth = 0;
  for (let i = closeIdx; i >= 0; i--) {
    const t = tokens[i].t;
    if (t === "rp") depth++;
    else if (t === "lp") {
      depth--;
      if (depth === 0) return i;
    }
  }
  return 0;
}

function countOpen(tokens: Tok[]): number {
  let n = 0;
  for (const t of tokens) {
    if (t.t === "lp") n++;
    else if (t.t === "rp") n--;
  }
  return n;
}

const isNonFinite = (z: Cx) => isReal(z) && !Number.isFinite(z.re);

// ---------- operand helpers ----------

function entryValue(o: { text: string; neg: boolean }): number {
  if (o.text === "" || o.text === ".") return 0;
  const v = Number(o.text);
  return o.neg ? -v : v;
}

function entryOut(o: { text: string; neg: boolean; shown?: string }): string {
  if (o.shown !== undefined) return o.shown;
  if (o.text === "") return "0";
  return o.neg ? `(-${o.text})` : o.text;
}

/** How an entry is written into the expression. Operators/brackets add a leading 0 to ".5"; "=" keeps it raw (observed). */
function entryDisp(o: { text: string; neg: boolean }, raw: boolean): string {
  let t = o.text === "" ? "0" : o.text;
  if (!raw && t.startsWith(".")) t = "0" + t;
  return o.neg ? `(-${t})` : t;
}

function currentValue(s: CalcState): Cx {
  const o = s.operand;
  if (o.kind === "entry") return cx(entryValue(o));
  if (o.kind === "value" || o.kind === "group") return o.val;
  return s.outVal;
}

/** Push the pending operand into the token list. Returns false if nothing had to be pushed (closed group). */
function commitOperand(s: CalcState, raw: boolean): CalcState {
  const o = s.operand;
  const afterE = s.tokens.length > 0 && s.tokens[s.tokens.length - 1].t === "op" && (s.tokens[s.tokens.length - 1] as { op: Op }).op === "E";
  let tok: Tok | null = null;
  if (o.kind === "entry") {
    const val = cx(entryValue(o));
    const t = o.text === "" ? "0" : o.text;
    const disp = afterE ? (o.neg ? `(-${t})` : `+${t}`) : entryDisp(o, raw);
    tok = { t: "num", disp, val };
  } else if (o.kind === "value") {
    tok = { t: "num", disp: afterE && isReal(o.val) && o.val.re >= 0 ? `+${o.disp}` : o.disp, val: o.val };
  } else if (o.kind === "none") {
    tok = { t: "num", disp: s.out, val: s.outVal };
  }
  return { ...s, tokens: tok ? [...s.tokens, tok] : s.tokens, operand: { kind: "none" } };
}

function resetKeep(s: CalcState): CalcState {
  return { ...initialCalc(s.angle), memory: s.memory };
}

function leaveAfterEq(s: CalcState): CalcState {
  return s.mode === "afterEq" ? { ...s, tokens: [], expr: null, mode: "normal" } : s;
}

// ---------- key handlers ----------

function pressDigit(s: CalcState, d: string): CalcState {
  if (s.mode === "error" || s.mode === "lockInf") return s;
  if (s.mode === "afterEq") s = resetKeep(s);
  const o = s.operand;
  let next: Operand;
  if (o.kind === "entry") {
    if (o.shown !== undefined) {
      next = { ...o, text: o.text + d, shown: o.shown + d };
    } else if (o.text === "0" || o.text === "") {
      next = { ...o, text: d };
    } else if (o.text.length >= MAX_ENTRY) {
      return s;
    } else {
      next = { ...o, text: o.text + d };
    }
  } else if (o.kind === "value" && o.origin === "const") {
    next = { kind: "entry", text: d, neg: false, shown: o.disp + d }; // observed quirk: "π 2" shows 3.1415926535897932
  } else if (o.kind === "group") {
    return s; // unverified: digit right after ")" — ignored
  } else {
    next = { kind: "entry", text: d, neg: false }; // replaces a unary result (observed: "9 sqrt 4" → 4) or nothing
  }
  return { ...s, operand: next, out: entryOut(next as { text: string; neg: boolean; shown?: string }), outVal: cx(entryValue(next as { text: string; neg: boolean })) };
}

function pressDot(s: CalcState): CalcState {
  if (s.mode === "error" || s.mode === "lockInf") return s;
  if (s.mode === "afterEq") s = resetKeep(s);
  const o = s.operand;
  let next: Operand;
  if (o.kind === "entry" && o.shown === undefined) {
    if (o.text === "" || o.text === "0") next = { ...o, text: "." };
    else if (o.text.includes(".") || o.text.length >= MAX_ENTRY) return s;
    else next = { ...o, text: o.text + "." };
  } else if (o.kind === "group") {
    return s;
  } else {
    next = { kind: "entry", text: ".", neg: false };
  }
  return { ...s, operand: next, out: entryOut(next as { text: string; neg: boolean }), outVal: cx(0) };
}

function pressBinary(s: CalcState, key: BinaryKey): CalcState {
  if (s.mode === "error" || s.mode === "lockInf") return s;
  const op = OP_OF[key];
  if (s.mode === "afterEq") s = leaveAfterEq(s);
  const last = s.tokens[s.tokens.length - 1];
  if (s.operand.kind === "none") {
    if (!last) s = { ...s, tokens: [{ t: "num", disp: "0", val: cx(0) }] }; // observed: "- 5 =" → "0-5"
    else if (last.t === "op") s = { ...s, tokens: s.tokens.slice(0, -1) }; // observed: "2 * * 3" → "2*3"
    else if (last.t === "lp") s = { ...s, tokens: [...s.tokens, { t: "num", disp: "0", val: cx(0) }] }; // unverified
  } else if (s.operand.kind !== "group") {
    s = commitOperand(s, false);
  } else {
    s = { ...s, operand: { kind: "none" } };
  }
  s = { ...s, tokens: [...s.tokens, { t: "op", op }] };
  if (op === "E") return s; // observed: EXP leaves the output line unchanged and shows "e+0"
  const open = openParenIndex(s.tokens);
  const inner = s.tokens.slice(open + 1, -1);
  const v = evaluate(inner);
  if (isNonFinite(v)) return { ...s, mode: "lockInf", out: fmtPlain(v), outVal: v }; // observed: "1 / 0 +" locks on (Infinity)
  return { ...s, out: fmtPlain(v), outVal: v };
}

function pressEquals(s: CalcState): CalcState {
  if (s.mode === "error") return s;
  if (s.mode === "afterEq") return s; // observed: repeated "=" changes nothing
  if (s.mode === "lockInf") {
    // observed: "1 / 0 + 1 =" → expression "(Infinity)", output "0"
    return { ...s, tokens: [], expr: s.out, out: "0", outVal: cx(0), mode: "afterEq", operand: { kind: "value", origin: "result", val: cx(0), disp: "0" } };
  }
  if (s.operand.kind === "group") s = { ...s, operand: { kind: "none" } };
  else s = commitOperand(s, true);
  let tokens = s.tokens;
  for (let n = countOpen(tokens); n > 0; n--) tokens = [...tokens, { t: "rp" }]; // observed: "( ( 2 =" → "((2))"
  const v = evaluate(tokens);
  const disp = fmtParen(v);
  return { ...s, tokens: [], expr: renderTokens(tokens), out: disp, outVal: v, mode: "afterEq", operand: { kind: "value", origin: "result", val: v, disp } };
}

function pressUnary(s: CalcState, key: UnaryKey): CalcState {
  if (s.mode === "error" || s.mode === "lockInf") return s;
  s = leaveAfterEq(s);
  const o = s.operand;
  let argDisp: string;
  let argVal: Cx;
  let tokens = s.tokens;
  if (o.kind === "entry") {
    argDisp = o.shown !== undefined ? o.text : entryDisp(o, false);
    argVal = cx(entryValue(o));
  } else if (o.kind === "value") {
    argDisp = o.disp;
    argVal = o.val;
  } else if (o.kind === "group") {
    const close = tokens.length - 1;
    tokens = tokens.slice(0, matchingOpen(tokens, close)); // observed: "( 2 + 3 ) x2" → "sqr(5)"
    argDisp = fmtParen(o.val);
    argVal = o.val;
  } else {
    argDisp = s.out; // observed: "abs" on a fresh calculator → "abs(0)"
    argVal = s.outVal;
  }
  const disp = `${unaryName(key, s.angle)}(${argDisp})`;
  try {
    const v = applyUnary(key, argVal, s.angle);
    return { ...s, tokens, operand: { kind: "value", origin: "unary", val: v, disp }, out: fmtPlain(v), outVal: v };
  } catch (e) {
    if (!(e instanceof MathError)) throw e;
    return { ...s, tokens, operand: { kind: "value", origin: "unary", val: cx(NaN), disp }, out: "Math Error", outVal: cx(NaN), mode: "error" };
  }
}

function pressNegate(s: CalcState): CalcState {
  if (s.mode === "error" || s.mode === "lockInf") return s;
  const o = s.operand;
  if (o.kind === "entry") {
    if (o.text === "" || o.text === "0" || o.shown !== undefined) return s; // observed: "+/-" on 0 does nothing
    const next = { ...o, neg: !o.neg };
    return { ...s, operand: next, out: entryOut(next), outVal: cx(entryValue(next)) };
  }
  if (o.kind === "value") {
    const v = cx(-o.val.re, o.val.im === 0 ? 0 : -o.val.im);
    const disp = fmtParen(v);
    // observed: the unary/result text disappears from the expression line ("9 sqrt +/-" → "", "(-3)")
    return { ...leaveAfterEq(s), operand: { kind: "value", origin: "negated", val: v, disp }, out: disp, outVal: v };
  }
  return s; // none / group: unverified, no-op
}

const PLAIN_NUMBER = /^-?\d*\.?\d*$/;

function pressBackspace(s: CalcState): CalcState {
  if (s.mode === "afterEq") return resetKeep(s); // observed: "5 + 3 = BS" → "", "0"
  if (s.mode === "error" || s.mode === "lockInf") return s;
  const o = s.operand;
  if (o.kind === "entry" && o.shown === undefined) {
    const text = o.text.slice(0, -1);
    const next = { kind: "entry" as const, text, neg: text === "" ? false : o.neg };
    return { ...s, operand: next, out: entryOut(next), outVal: cx(entryValue(next)) };
  }
  // observed: "1 2 + BS" edits the displayed intermediate "12" → "1"
  if (!PLAIN_NUMBER.test(s.out)) return s;
  let text = s.out.slice(0, -1);
  let neg = false;
  if (text.startsWith("-")) {
    neg = true;
    text = text.slice(1);
  }
  const next = { kind: "entry" as const, text, neg: text === "" ? false : neg };
  return { ...s, operand: next, out: entryOut(next), outVal: cx(entryValue(next)) };
}

function pressOpen(s: CalcState): CalcState {
  if (s.mode === "error" || s.mode === "lockInf") return s;
  if (s.mode === "afterEq") s = resetKeep(s);
  const o = s.operand;
  if (o.kind !== "none" && !(o.kind === "entry" && o.text === "")) return s; // unverified: "(" after a number is ignored
  return { ...s, operand: { kind: "none" }, tokens: [...s.tokens, { t: "lp" }], out: "0", outVal: cx(0) };
}

function pressClose(s: CalcState): CalcState {
  if (s.mode === "error" || s.mode === "lockInf" || s.mode === "afterEq") return s;
  if (countOpen(s.tokens) <= 0) return s; // observed: "7 )" does nothing
  if (s.operand.kind !== "group") s = commitOperand(s, false);
  const tokens: Tok[] = [...s.tokens, { t: "rp" }];
  const open = matchingOpen(tokens, tokens.length - 1);
  const v = evaluate(tokens.slice(open + 1, -1));
  return { ...s, tokens, operand: { kind: "group", val: v }, out: fmtParen(v), outVal: v };
}

function pressConst(s: CalcState, which: "pi" | "e"): CalcState {
  if (s.mode === "error" || s.mode === "lockInf") return s;
  if (s.mode === "afterEq") s = resetKeep(s);
  if (s.operand.kind === "group") return s;
  const v = which === "pi" ? Math.PI : Math.E;
  return { ...s, operand: { kind: "value", origin: "const", val: cx(v), disp: String(v) }, out: String(v), outVal: cx(v) };
}

function pressMemory(s: CalcState, key: MemoryKey): CalcState {
  const cur = currentValue(s);
  switch (key) {
    case "MC":
      return { ...s, memory: 0 };
    case "MS":
      return isReal(cur) && Number.isFinite(cur.re) ? { ...s, memory: cur.re } : s; // observed: MS keeps the entry open
    case "M+":
      return isReal(cur) && Number.isFinite(cur.re) ? { ...s, memory: s.memory + cur.re } : s;
    case "M-":
      return isReal(cur) && Number.isFinite(cur.re) ? { ...s, memory: s.memory - cur.re } : s;
    case "MR": {
      if (s.mode === "error" || s.mode === "lockInf") return s;
      const base = s.mode === "afterEq" ? resetKeep(s) : s;
      const disp = fmtNumber(s.memory); // observed: MR shows "-47" without parentheses
      return { ...base, memory: s.memory, operand: { kind: "value", origin: "memory", val: cx(s.memory), disp }, out: disp, outVal: cx(s.memory) };
    }
  }
}

const UNARY_KEYS = new Set<string>([
  "sin", "cos", "tan", "asin", "acos", "atan", "sinh", "cosh", "tanh", "asinh", "acosh", "atanh",
  "log2", "ln", "log", "fact", "ex", "10x", "x3", "x2", "sqrt", "cbrt", "abs", "inv",
]);
const BINARY_KEYS = new Set<string>(["+", "-", "*", "/", "xy", "%", "mod", "yroot", "logyx", "EXP"]);
const MEMORY_KEYS = new Set<string>(["MC", "MR", "MS", "M+", "M-"]);

export function press(s: CalcState, key: CalcKey): CalcState {
  if (/^[0-9]$/.test(key)) return pressDigit(s, key);
  if (key === ".") return pressDot(s);
  if (BINARY_KEYS.has(key)) return pressBinary(s, key as BinaryKey);
  if (UNARY_KEYS.has(key)) return pressUnary(s, key as UnaryKey);
  if (MEMORY_KEYS.has(key)) return pressMemory(s, key as MemoryKey);
  switch (key) {
    case "=": return pressEquals(s);
    case "C": return resetKeep(s);
    case "BS": return pressBackspace(s);
    case "(": return pressOpen(s);
    case ")": return pressClose(s);
    case "+/-": return pressNegate(s);
    case "pi": return pressConst(s, "pi");
    case "e": return pressConst(s, "e");
  }
  return s;
}

export function pressAll(s: CalcState, keys: CalcKey[]): CalcState {
  return keys.reduce(press, s);
}
