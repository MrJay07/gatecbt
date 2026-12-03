"use client";

import type { ReactNode } from "react";
import type { QStatus } from "@/domain/attempt";
import s from "./cbt.module.css";

/** Neutral header: same layout as the reference, but no GATE/IIT logos or official banner (decision D3). */
export function Header() {
  return (
    <header className={s.header}>
      <div>
        <div className={s.headerTitle}>GATE MINING ENGINEERING (MN) — PRACTICE CBT</div>
        <div className={s.headerSub}>Unofficial practice test built from the official GATE question papers</div>
      </div>
    </header>
  );
}

export function SubHeader({ title, children }: { title: string; children?: ReactNode }) {
  return (
    <div className={s.subHeader}>
      <span>{title}</span>
      {children ? <div className={s.subHeaderLinks}>{children}</div> : null}
    </div>
  );
}

export function Footer() {
  return <footer className={s.footer}>Practice CBT · unofficial · questions and keys from the official GATE MN papers</footer>;
}

export function Avatar({ className }: { className?: string }) {
  return (
    <svg className={className} viewBox="0 0 94 101" aria-hidden="true">
      <rect width="94" height="101" fill="#eef2f6" />
      <circle cx="47" cy="38" r="18" fill="#9aa8b6" />
      <path d="M14 101c2-22 16-34 33-34s31 12 33 34z" fill="#9aa8b6" />
    </svg>
  );
}

export function CalculatorIcon() {
  return (
    <svg width="22" height="26" viewBox="0 0 22 26" aria-hidden="true">
      <rect x="1" y="1" width="20" height="24" rx="3" fill="#f39c12" stroke="#c97c06" />
      <rect x="4" y="4" width="14" height="5" rx="1" fill="#fff6e0" />
      {[0, 1, 2].map((r) =>
        [0, 1, 2].map((c) => <rect key={`${r}${c}`} x={4 + c * 5} y={12 + r * 4} width="3.4" height="2.6" rx="0.6" fill="#fff" />),
      )}
    </svg>
  );
}

export const STATUS_LABEL: Record<QStatus, string> = {
  notVisited: "Not Visited",
  notAnswered: "Not Answered",
  answered: "Answered",
  marked: "Marked for Review",
  answeredMarked: "Answered & Marked for Review (will also be evaluated)",
};

/** The five question-status shapes, drawn in CSS to match the reference palette. */
export function StatusShape({
  status,
  label,
  size,
  onClick,
  current,
  ariaLabel,
  tabIndex,
  onKeyDown,
  buttonRef,
}: {
  status: QStatus;
  label: string | number;
  size: "palette" | "legend";
  onClick?: () => void;
  current?: boolean;
  ariaLabel?: string;
  tabIndex?: number;
  onKeyDown?: (e: React.KeyboardEvent) => void;
  buttonRef?: (el: HTMLButtonElement | null) => void;
}) {
  const cls = [s.q, size === "palette" ? s.qPal : s.qLeg, s[status]].join(" ");
  const tick = status === "answeredMarked" ? <span className={s.tick}>✓</span> : null;
  if (size === "legend") {
    return (
      <span className={cls} aria-hidden="true">
        {label}
        {tick}
      </span>
    );
  }
  return (
    <button
      ref={buttonRef}
      type="button"
      className={cls}
      onClick={onClick}
      onKeyDown={onKeyDown}
      aria-current={current ? "true" : undefined}
      aria-label={ariaLabel}
      title={STATUS_LABEL[status].replace(" (will also be evaluated)", "")}
      tabIndex={tabIndex}
    >
      {label}
      {tick}
    </button>
  );
}
