/**
 * Renders worked solutions (Markdown + LaTeX) to HTML at build time, so the browser needs only KaTeX's CSS.
 * Raw HTML in the Markdown is dropped (remark-rehype default), and KaTeX runs without `trust`, so the output
 * contains only Markdown structure and typeset maths.
 */
import rehypeKatex from "rehype-katex";
import rehypeStringify from "rehype-stringify";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import remarkParse from "remark-parse";
import remarkRehype from "remark-rehype";
import { unified } from "unified";
import type { Solution, SolutionFile } from "../src/domain/schema";

const processor = unified().use(remarkParse).use(remarkGfm).use(remarkMath).use(remarkRehype).use(rehypeKatex, { strict: "ignore" }).use(rehypeStringify);

export interface Rendered {
  html: string;
  errors: string[];
}

export function renderMarkdown(md: string): Rendered {
  const file = processor.processSync(md);
  const html = String(file);
  const errors = file.messages.map((m) => `${m.reason}${m.cause instanceof Error ? `: ${m.cause.message}` : ""}`);
  // KaTeX marks maths it could not parse with a katex-error span (its title holds the parse error)
  for (const m of html.matchAll(/class="katex-error" title="([^"]*)"/g)) errors.push(m[1].replace(/&#x27;/g, "'").replace(/&quot;/g, '"'));
  return { html, errors };
}

/** Render a one-paragraph field without its wrapping <p>. */
export function renderInline(md: string): Rendered {
  const r = renderMarkdown(md);
  const m = /^<p>([\s\S]*)<\/p>\s*$/.exec(r.html.trim());
  return { html: m && !m[1].includes("<p>") ? m[1] : r.html, errors: r.errors };
}

export interface SolutionHtml {
  concept: string;
  steps: string;
  optionAnalysis: Record<string, string> | null;
  commonMistakes: string[];
  keyNote: string | null;
}

/** Every field a learner reads, rendered; `errors` names the solution and field of any maths that did not typeset. */
export function renderSolution(s: Solution): { html: SolutionHtml; errors: string[] } {
  const errors: string[] = [];
  const take = (field: string, r: Rendered) => {
    for (const e of r.errors) errors.push(`${s.questionId} ${field}: ${e}`);
    return r.html;
  };
  return {
    html: {
      concept: take("concept", renderInline(s.concept)),
      steps: take("steps", renderMarkdown(s.steps)),
      optionAnalysis: s.optionAnalysis ? Object.fromEntries(Object.entries(s.optionAnalysis).map(([k, v]) => [k, take(`option ${k}`, renderInline(v))])) : null,
      commonMistakes: s.commonMistakes.map((m, i) => take(`mistake ${i + 1}`, renderInline(m))),
      keyNote: s.keyNote ? take("keyNote", renderInline(s.keyNote)) : null,
    },
    errors,
  };
}

export function renderSolutionFile(f: SolutionFile) {
  const errors: string[] = [];
  const solutions = f.solutions.map((s) => {
    const r = renderSolution(s);
    errors.push(...r.errors);
    return { ...s, html: r.html };
  });
  return { file: { ...f, solutions }, errors };
}
