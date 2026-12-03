/**
 * Numerical Answer Type (NAT) input handling.
 * The reference keypad offers 0-9, ".", "-", Backspace, ←, → and Clear All; physical
 * number keys are accepted and letters are blocked (observed). Answers are compared as numbers.
 */

const NAT_PATTERN = /^-?(\d+\.?\d*|\.\d+)$/;

/** Parse a typed NAT answer. Returns null when it is not a number (e.g. "", "-", ".", "1.2.3"). */
export function parseNat(text: string): number | null {
  const t = text.trim();
  if (!NAT_PATTERN.test(t)) return null;
  const v = Number(t);
  return Number.isFinite(v) ? v : null;
}

/** True when the value lies inside any of the official key's ranges, ends included. */
export function inAnyRange(value: number, ranges: ReadonlyArray<{ lo: number; hi: number }>): boolean {
  return ranges.some((r) => value >= r.lo && value <= r.hi);
}

/** Characters the NAT box accepts from a physical keyboard. */
export function isAllowedNatChar(ch: string): boolean {
  return /^[0-9.-]$/.test(ch);
}

export interface NatEdit {
  text: string;
  caret: number;
}

export type NatKey = "0" | "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9" | "." | "-" | "Backspace" | "Left" | "Right" | "ClearAll";

/** Apply one virtual-keypad key. Character keys insert at the caret, as the reference text box does. */
export function natKeypad(state: NatEdit, key: NatKey): NatEdit {
  const { text, caret } = state;
  switch (key) {
    case "Backspace":
      return caret > 0 ? { text: text.slice(0, caret - 1) + text.slice(caret), caret: caret - 1 } : state;
    case "Left":
      return { text, caret: Math.max(0, caret - 1) };
    case "Right":
      return { text, caret: Math.min(text.length, caret + 1) };
    case "ClearAll":
      return { text: "", caret: 0 };
    default:
      return { text: text.slice(0, caret) + key + text.slice(caret), caret: caret + 1 };
  }
}
