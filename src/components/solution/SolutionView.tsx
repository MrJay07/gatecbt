import "katex/dist/katex.min.css";
import { formatSolutionAnswer } from "@/domain/display";
import type { PublishedSolution } from "@/lib/bank";

const LETTERS = ["A", "B", "C", "D"] as const;

/** HTML rendered at build time from this app's own solution data (no raw HTML allowed; see scripts/renderSolutions.ts). */
function Html({ html, as: Tag = "div", className }: { html: string; as?: "div" | "span" | "li"; className?: string }) {
  return <Tag className={className} dangerouslySetInnerHTML={{ __html: html }} />;
}

function KeyCheck({ sol }: { sol: PublishedSolution }) {
  const note = sol.html.keyNote ? <Html as="span" html={sol.html.keyNote} /> : null;
  switch (sol.keyCheck) {
    case "agrees":
      return (
        <p className="text-[#006300]">
          ✓ Agrees with the official key ({sol.officialKey}).
        </p>
      );
    case "disagrees":
      return (
        <div className="rounded border border-[#f0c36d] bg-[#fffaf0] px-3 py-2">
          <b>⚠ This solution disagrees with the official key ({sol.officialKey}).</b> Your score uses the official key. {note}
        </div>
      );
    case "ambiguous-key-accepts-both":
      return (
        <div className="rounded border border-gray-200 bg-white px-3 py-2">
          <b>The official key ({sol.officialKey}) accepts two readings.</b> {note}
        </div>
      );
    case "mta":
      return (
        <div className="rounded border border-gray-200 bg-white px-3 py-2">
          <b>Marks to all.</b> {note}
        </div>
      );
    case "key-missing":
      return <div className="rounded border border-gray-200 bg-white px-3 py-2">{note}</div>;
  }
}

/** A worked solution, labelled unofficial. Shown only after a test, or in the question bank. */
export function SolutionView({ sol }: { sol: PublishedSolution }) {
  const v = sol.verification;
  const provenance = [
    v.keySeenBeforeSolving ? "revised after the official key was seen" : "solved without seeing the official key",
    v.numericScript ? "numbers re-computed by a script" : null,
    v.secondPass === "agrees" ? "confirmed by a second check" : v.secondPass === "differs" ? "corrected by a second check" : null,
    sol.status === "expert-reviewed" ? "reviewed by a subject expert" : "not yet reviewed by a subject expert",
  ].filter(Boolean);
  return (
    <div className="space-y-3 text-[13.5px] leading-relaxed">
      <div className="flex flex-wrap items-baseline gap-x-2">
        <b className="text-[15px]">Worked solution</b>
        <span className="text-[12px] text-gray-600">unofficial · AI-prepared · the official key decides the score</span>
      </div>
      <KeyCheck sol={sol} />
      <p>
        <b>Concept.</b> <Html as="span" html={sol.html.concept} />
      </p>
      <Html className="sol-md" html={sol.html.steps} />
      {/* the steps normally end with their own "Answer:" line; add one only if they do not */}
      {/Answer\s*:/.test(sol.steps) ? null : (
        <p>
          <b>Answer by this solution:</b> {formatSolutionAnswer(sol.answer)}
        </p>
      )}
      {sol.html.optionAnalysis ? (
        <div>
          <b>Option by option</b>
          <ul className="sol-list">
            {LETTERS.filter((l) => sol.html.optionAnalysis?.[l]).map((l) => (
              <li key={l}>
                <b>({l})</b> <Html as="span" html={sol.html.optionAnalysis![l]} />
              </li>
            ))}
          </ul>
        </div>
      ) : null}
      {sol.html.commonMistakes.length ? (
        <div>
          <b>Common mistakes</b>
          <ul className="sol-list">
            {sol.html.commonMistakes.map((m, i) => (
              <Html key={i} as="li" html={m} />
            ))}
          </ul>
        </div>
      ) : null}
      {sol.concepts.length ? <p className="text-[12px] text-gray-600">Concepts: {sol.concepts.join(" · ")}</p> : null}
      <p className="text-[12px] text-gray-500">{provenance.join("; ")}.</p>
    </div>
  );
}
