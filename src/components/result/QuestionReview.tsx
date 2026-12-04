"use client";

import { Fragment, useMemo, useState } from "react";
import { Snapshot } from "@/components/cbt/QuestionView";
import type { ReviewItem } from "@/domain/analysis";
import { formatDuration, formatKey, formatResponse, formatSignedMarks, OUTCOME_LABEL, sourceLabel, STATUS_TEXT } from "@/domain/display";
import type { Question } from "@/domain/schema";
import { SolutionView } from "@/components/solution/SolutionView";
import type { PublishedSolution } from "@/lib/bank";

type Filter = "all" | "correct" | "wrong" | "unattempted" | "marked" | "not-evaluated";

const FILTERS: { id: Filter; label: string; match: (i: ReviewItem) => boolean }[] = [
  { id: "all", label: "All", match: () => true },
  { id: "correct", label: "Correct", match: (i) => i.result.outcome === "correct" },
  { id: "wrong", label: "Wrong", match: (i) => i.result.outcome === "wrong" },
  { id: "unattempted", label: "Not attempted", match: (i) => i.result.outcome === "unattempted" },
  { id: "marked", label: "Marked for review", match: (i) => i.status === "marked" || i.status === "answeredMarked" },
  { id: "not-evaluated", label: "Not evaluated / marks to all", match: (i) => ["not-evaluated", "linked-not-evaluated", "mta"].includes(i.result.outcome) },
];

const FLAG_TEXT: Record<string, string> = {
  "key-needs-review": "The survey of the key noted something to check here; the official key is used exactly as published.",
  "tag-sources-disagree": "Topic uncertain: the automatic tag and the worked solution name different topics.",
};
const HIDDEN_FLAGS = new Set(["has-figure", "official-key-mta"]);

const OUTCOME_CLASS: Record<string, string> = {
  correct: "text-[#006300]",
  wrong: "text-[#b42318]",
};

function keySourceText(q: Question): string {
  const file = q.keySource.file.split("/").pop() ?? q.keySource.file;
  const where = q.keySource.page ? `${file}, page ${q.keySource.page}` : file;
  return q.keySource.method === "in-paper-marking" ? `as marked in the official question paper (${where})` : `from the official answer key (${where})`;
}

/** "loading" while the solution files are fetched; null when they could not be loaded. */
type Solutions = Map<string, PublishedSolution> | "loading" | null;

function Details({ item, solutions }: { item: ReviewItem; solutions: Solutions }) {
  const { q, result } = item;
  const tag = q.tags[0];
  const flags = q.flags.filter((f) => !HIDDEN_FLAGS.has(f));
  return (
    <div className="space-y-2 bg-gray-50 px-3 py-3 text-[13px]">
      <dl className="grid gap-x-4 gap-y-1 sm:grid-cols-[max-content_1fr]">
        <dt className="font-semibold">Your answer</dt>
        <dd>
          {formatResponse(item.saved)} <span className="text-gray-600">· {STATUS_TEXT[item.status]}</span>
          {item.saved && !item.counted ? (
            <span className="block text-[#92400e]">Not counted: answered-and-marked questions are not evaluated under the rules used for this question.</span>
          ) : null}
        </dd>
        <dt className="font-semibold">Official key</dt>
        <dd>
          {formatKey(q.key)} <span className="text-gray-600">· {keySourceText(q)}</span>
          {q.key.kind === "missing" || q.key.kind === "mismatch" ? <span className="block text-gray-600">{q.key.note}</span> : null}
        </dd>
        <dt className="font-semibold">Result</dt>
        <dd>
          {OUTCOME_LABEL[result.outcome]}, {formatSignedMarks(result.marks)} of {result.maxMarks} mark{result.maxMarks === 1 ? "" : "s"}
          {result.penaltyApplied ? ` (penalty ${formatSignedMarks(-result.penaltyApplied)})` : ""}
          {result.reason ? <span className="block text-gray-600">{result.reason}</span> : null}
        </dd>
        <dt className="font-semibold">Topic</dt>
        <dd>
          {tag ? `${tag.area}${tag.section !== "GA" && tag.section !== "OUT" ? ` (syllabus section ${tag.section})` : ""}` : "No tag"}
          <span className="text-gray-600"> · {tag?.confidence ?? "—"} confidence, assigned automatically, not yet reviewed</span>
        </dd>
        <dt className="font-semibold">Time on question</dt>
        <dd>
          {formatDuration(item.timeMs)} over {item.visits} visit{item.visits === 1 ? "" : "s"}
        </dd>
        {flags.length ? (
          <>
            <dt className="font-semibold">Notes</dt>
            <dd>
              {flags.map((f) => (
                <span key={f} className="block">
                  {FLAG_TEXT[f] ?? f}
                </span>
              ))}
            </dd>
          </>
        ) : null}
      </dl>
      <div className="overflow-x-auto rounded border border-gray-200 bg-white p-2">
        <Snapshot q={q} />
      </div>
      <WorkedSolution id={q.id} solutions={solutions} />
    </div>
  );
}

function WorkedSolution({ id, solutions }: { id: string; solutions: Solutions }) {
  if (solutions === "loading") return <p className="text-gray-500">Loading the worked solution…</p>;
  if (solutions === null) return <p className="text-gray-500">The worked solutions could not be loaded.</p>;
  const sol = solutions.get(id);
  if (!sol) return <p className="text-gray-500">No worked solution has been written for this question yet.</p>;
  return (
    <details className="rounded border border-gray-200 bg-white">
      <summary className="cursor-pointer px-3 py-2 font-semibold text-[#147eb3]">Worked solution (unofficial)</summary>
      <div className="border-t border-gray-100 px-3 py-3">
        <SolutionView sol={sol} />
      </div>
    </details>
  );
}

export function QuestionReview({ items, solutions }: { items: ReviewItem[]; solutions: Solutions }) {
  const [filter, setFilter] = useState<Filter>("all");
  const [topic, setTopic] = useState("all");
  const [open, setOpen] = useState<Set<string>>(() => new Set());

  const topics = useMemo(() => {
    const m = new Map<string, string>();
    for (const i of items) if (!m.has(i.topicKey)) m.set(i.topicKey, i.q.tags[0]?.confidence === "low" ? "Topic uncertain (low-confidence tag)" : (i.q.tags[0]?.area ?? "No tag"));
    return [...m].sort((a, b) => a[1].localeCompare(b[1]));
  }, [items]);

  const match = FILTERS.find((f) => f.id === filter)!.match;
  const shown = items.filter((i) => match(i) && (topic === "all" || i.topicKey === topic));
  const allOpen = shown.length > 0 && shown.every((i) => open.has(i.q.id));
  const toggle = (id: string) =>
    setOpen((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });

  return (
    <div>
      <div className="flex flex-wrap items-center gap-2">
        {FILTERS.map((f) => {
          const n = items.filter(f.match).length;
          return (
            <button
              key={f.id}
              type="button"
              aria-pressed={filter === f.id}
              className={`rounded border px-2 py-0.5 text-[13px] ${filter === f.id ? "border-[#147eb3] bg-[#147eb3] text-white" : "border-gray-300 text-gray-700 hover:border-gray-500"}`}
              onClick={() => setFilter(f.id)}
            >
              {f.label} ({n})
            </button>
          );
        })}
        <label className="ml-auto flex items-center gap-1 text-[13px]">
          Topic
          <select className="max-w-56 rounded border border-gray-300 px-1 py-0.5" value={topic} onChange={(e) => setTopic(e.target.value)}>
            <option value="all">All topics</option>
            {topics.map(([k, label]) => (
              <option key={k} value={k}>
                {label}
              </option>
            ))}
          </select>
        </label>
      </div>
      <div className="mt-2 flex items-center justify-between text-[13px] text-gray-600">
        <span>
          {shown.length} question{shown.length === 1 ? "" : "s"}
        </span>
        <button
          type="button"
          className="text-[#147eb3] hover:underline disabled:text-gray-400"
          disabled={!shown.length}
          onClick={() => setOpen(allOpen ? new Set() : new Set(shown.map((i) => i.q.id)))}
        >
          {allOpen ? "Hide all questions" : "Show all questions in this list"}
        </button>
      </div>
      <div className="mt-1 overflow-x-auto">
        <table className="w-full border-collapse text-[13px]">
          <thead>
            <tr className="bg-gray-50 text-left">
              <th className="border-b border-gray-300 px-2 py-1">No.</th>
              <th className="border-b border-gray-300 px-2 py-1">Source</th>
              <th className="border-b border-gray-300 px-2 py-1">Topic</th>
              <th className="border-b border-gray-300 px-2 py-1">Type</th>
              <th className="border-b border-gray-300 px-2 py-1 whitespace-nowrap">Your answer</th>
              <th className="border-b border-gray-300 px-2 py-1">Key</th>
              <th className="border-b border-gray-300 px-2 py-1">Result</th>
              <th className="border-b border-gray-300 px-2 py-1 text-right">Marks</th>
              <th className="border-b border-gray-300 px-2 py-1 text-right">Time</th>
              <th className="border-b border-gray-300 px-2 py-1" />
            </tr>
          </thead>
          <tbody>
            {shown.map((i) => {
              const isOpen = open.has(i.q.id);
              return (
                <Fragment key={i.q.id}>
                  <tr className={isOpen ? "bg-gray-50" : undefined}>
                    <td className="border-b border-gray-100 px-2 py-1 whitespace-nowrap">{i.shownNo}</td>
                    <td className="border-b border-gray-100 px-2 py-1 whitespace-nowrap">{sourceLabel(i.q)}</td>
                    <td className="border-b border-gray-100 px-2 py-1">{i.q.tags[0]?.area ?? "—"}</td>
                    <td className="border-b border-gray-100 px-2 py-1 whitespace-nowrap">
                      {i.q.type}, {i.q.marks}m
                    </td>
                    <td className="border-b border-gray-100 px-2 py-1">{formatResponse(i.counted ? i.saved : null)}</td>
                    <td className="border-b border-gray-100 px-2 py-1">{formatKey(i.q.key)}</td>
                    <td className={`border-b border-gray-100 px-2 py-1 font-semibold whitespace-nowrap ${OUTCOME_CLASS[i.result.outcome] ?? "text-gray-700"}`}>
                      {i.result.outcome === "correct" ? "✓ " : i.result.outcome === "wrong" ? "✗ " : ""}
                      {OUTCOME_LABEL[i.result.outcome]}
                    </td>
                    <td className="border-b border-gray-100 px-2 py-1 text-right tabular-nums">{formatSignedMarks(i.result.marks)}</td>
                    <td className="border-b border-gray-100 px-2 py-1 text-right tabular-nums whitespace-nowrap">{formatDuration(i.timeMs)}</td>
                    <td className="border-b border-gray-100 px-2 py-1 text-right">
                      <button type="button" className="text-[#147eb3] hover:underline whitespace-nowrap" aria-expanded={isOpen} onClick={() => toggle(i.q.id)}>
                        {isOpen ? "Hide" : "Show question"}
                      </button>
                    </td>
                  </tr>
                  {isOpen ? (
                    <tr>
                      <td colSpan={10} className="border-b border-gray-200 p-0">
                        <Details item={i} solutions={solutions} />
                      </td>
                    </tr>
                  ) : null}
                </Fragment>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}
