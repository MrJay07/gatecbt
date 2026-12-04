"use client";

import { useEffect, useRef, useState } from "react";
import { formatPct } from "@/domain/display";
import { DATA_BLUE } from "@/components/result/ui";

export interface TrendPoint {
  id: string;
  at: number;
  /** Net marks ÷ marks available (may be below zero). */
  pct: number;
  title: string;
  detail: string;
}

const H = 220;
const M = { left: 44, right: 56, top: 14, bottom: 30 };
const GRID = "#e1e0d9";
const AXIS = "#c3c2b7";
const MUTED = "#6b6a66";

/** Score over successive finished tests: one series, so no legend; hover or arrow keys show each test. */
export function TrendChart({ points }: { points: TrendPoint[] }) {
  const box = useRef<HTMLDivElement>(null);
  // drawn at the container's real width, so the text keeps its real size on a phone
  const [W, setW] = useState(720);
  useEffect(() => {
    const el = box.current;
    if (!el) return;
    const ro = new ResizeObserver(([entry]) => setW(Math.max(280, Math.round(entry.contentRect.width))));
    ro.observe(el);
    return () => ro.disconnect();
  }, []);
  return (
    <div className="relative" ref={box}>
      {points.length < 2 ? <p className="text-gray-600">Finish at least two tests to see how your score changes over time.</p> : <Plot points={points} W={W} />}
    </div>
  );
}

function Plot({ points, W }: { points: TrendPoint[]; W: number }) {
  const [active, setActive] = useState<number | null>(null);
  const svg = useRef<SVGSVGElement>(null);

  const lo = Math.min(0, Math.floor(Math.min(...points.map((p) => p.pct)) * 4) / 4);
  const hi = Math.max(1, Math.ceil(Math.max(...points.map((p) => p.pct)) * 4) / 4);
  const x = (i: number) => M.left + (i * (W - M.left - M.right)) / (points.length - 1);
  const y = (v: number) => M.top + ((hi - v) * (H - M.top - M.bottom)) / (hi - lo);
  const ticks: number[] = [];
  for (let v = lo; v <= hi + 1e-9; v += 0.25) ticks.push(Math.round(v * 100) / 100);
  const path = points.map((p, i) => `${i ? "L" : "M"}${x(i).toFixed(1)},${y(p.pct).toFixed(1)}`).join(" ");
  const last = points.length - 1;
  // tests all on one day are told apart by time; otherwise by date
  const oneDay = new Date(points[0].at).toDateString() === new Date(points[last].at).toDateString();
  const dateLabel = (t: number) =>
    oneDay ? new Date(t).toLocaleTimeString(undefined, { hour: "numeric", minute: "2-digit" }) : new Date(t).toLocaleDateString(undefined, { day: "numeric", month: "short" });
  const xLabels = [...new Set([0, Math.round(last / 2), last])];

  const pick = (clientX: number) => {
    const rect = svg.current?.getBoundingClientRect();
    if (!rect) return;
    const px = ((clientX - rect.left) / rect.width) * W;
    const i = Math.round(((px - M.left) / (W - M.left - M.right)) * last);
    setActive(Math.max(0, Math.min(last, i)));
  };

  const a = active === null ? null : points[active];
  return (
    <>
      <svg
        ref={svg}
        viewBox={`0 0 ${W} ${H}`}
        width={W}
        height={H}
        className="block touch-none select-none outline-offset-2"
        role="img"
        tabIndex={0}
        aria-label={`Score in your last ${points.length} finished tests, oldest first: ${points.map((p) => formatPct(p.pct)).join(", ")}. Use the arrow keys to read each test.`}
        onPointerMove={(e) => pick(e.clientX)}
        onPointerDown={(e) => pick(e.clientX)}
        onPointerLeave={() => setActive(null)}
        onBlur={() => setActive(null)}
        onKeyDown={(e) => {
          if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
            e.preventDefault();
            setActive((cur) => Math.max(0, Math.min(last, (cur ?? (e.key === "ArrowRight" ? -1 : last + 1)) + (e.key === "ArrowRight" ? 1 : -1))));
          }
        }}
      >
        {ticks.map((t) => (
          <g key={t}>
            <line x1={M.left} x2={W - M.right} y1={y(t)} y2={y(t)} stroke={t === 0 ? AXIS : GRID} strokeWidth={1} />
            <text x={M.left - 6} y={y(t)} dy="0.32em" textAnchor="end" fontSize={11} fill={MUTED} style={{ fontVariantNumeric: "tabular-nums" }}>
              {formatPct(t)}
            </text>
          </g>
        ))}
        {xLabels.map((i) => (
          <text key={i} x={x(i)} y={H - 8} textAnchor={i === 0 ? "start" : i === last ? "end" : "middle"} fontSize={11} fill={MUTED}>
            {dateLabel(points[i].at)}
          </text>
        ))}
        {a ? <line x1={x(active!)} x2={x(active!)} y1={M.top} y2={H - M.bottom} stroke={AXIS} strokeWidth={1} /> : null}
        <path d={path} fill="none" stroke={DATA_BLUE} strokeWidth={2} strokeLinejoin="round" strokeLinecap="round" />
        {points.map((p, i) => (
          <circle key={p.id} cx={x(i)} cy={y(p.pct)} r={active === i ? 6 : 4} fill={DATA_BLUE} stroke="#ffffff" strokeWidth={2} />
        ))}
        <text x={x(last) + 8} y={y(points[last].pct)} dy="0.32em" fontSize={12} fill="#222222" fontWeight={600}>
          {formatPct(points[last].pct)}
        </text>
      </svg>
      {a ? (
        <div
          className="pointer-events-none absolute top-0 z-10 w-56 rounded border border-gray-200 bg-white px-2 py-1 text-[12px] shadow"
          style={{ left: `calc(${(x(active!) / W) * 100}% ${active! > last / 2 ? "- 14.5rem" : "+ 0.75rem"})` }}
          role="status"
        >
          <div className="text-[15px] font-semibold">{formatPct(a.pct)}</div>
          <div className="text-gray-700">{a.title}</div>
          <div className="text-gray-500">
            {new Date(a.at).toLocaleString()} · {a.detail}
          </div>
        </div>
      ) : null}
    </>
  );
}
