/**
 * Deadline-based countdown. The attempt stores an absolute deadline, so a refresh, crash or
 * closed tab resumes with the correct remaining time (the reference's clock is server-side and
 * keeps running too).
 */

export function remainingMs(deadline: number, now: number): number {
  return Math.max(0, deadline - now);
}

/** "179:42" as the reference shows it: whole minutes (may exceed 99) and two-digit seconds. */
export function formatClock(ms: number): string {
  const total = Math.ceil(Math.max(0, ms) / 1000);
  const m = Math.floor(total / 60);
  const s = total % 60;
  return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
}

export function isTimeUp(deadline: number, now: number): boolean {
  return now >= deadline;
}

/** Tooltip shown on the locked Submit button (observed text on the reference). */
export function submitLockedTooltip(deadline: number, now: number): string {
  return `Submit' button will be enabled after ${formatClock(remainingMs(deadline, now))}  (MM:SS)`;
}
