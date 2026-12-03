# GATE Mining Engineering (MN) — Practice CBT (unofficial)

A computer-based test (CBT) practice app for GATE Mining Engineering, built from the official question papers and answer keys for 2007–2026. The screens follow the official GATE mock test closely. The app is unofficial and is not affiliated with GATE or any IIT.

> **Status: Phase 1 (foundation) complete.** The scoring, rules, timer, navigation and calculator logic are implemented and tested. The exam screens come in Phase 2 and the question bank import in Phase 3. See [`docs/PLAN.md`](docs/PLAN.md) for the full plan and [`docs/source-survey.md`](docs/source-survey.md) for what the source papers contain.

## Requirements
- Node.js ≥ 20.9 (developed on Node 26) and npm.
- For the PDF import pipeline (Phase 3): Python 3.12 with PyMuPDF (`pip install pymupdf`).

No environment variables, database or accounts are needed. Attempts are stored in the browser.

## Commands
```bash
npm install
npm run dev          # local site at http://localhost:3000
npm test             # unit tests (Vitest)
npm run typecheck
npm run lint
npm run validate     # data checks + per-year completeness report (add -- --verbose for every item)
npm run check        # all of the above
npm run build        # validate, then production build
```

npm 11 holds back esbuild's optional install script. The project doesn't need it, so leave it unapproved.

## How the data is organised
| Path | What it holds |
|---|---|
| `data/rules/MN<year>.json` | That year's exam rules: duration, sections and order, penalties, linked-answer rules. Each rule has a **verbatim quote and source**. Rules a paper does not state are left `null`. |
| `data/rules/GATE2027-reference.json` | Rules observed on the official GATE 2027 MN mock. They are the labelled fallback for unstated fields. |
| `data/syllabus/mn-2027.json` | GATE 2027 MN syllabus taxonomy (6 sections, 20 areas), copied verbatim. |
| `data/solutions/MN<year>.json` | Worked solutions (unofficial, AI-prepared), each checked against the official key. |
| `data/papers/MN<year>.json` | The question bank: questions, official keys, tags and original-image snapshots. Phase 3. |
| `sources/manifest.json` | Drive file IDs + SHA-256 of every source PDF. The PDFs themselves (`sources/pdf/`) are git-ignored. |
| `sources/survey/` | Provisional per-question index from reading every page of every paper (no question text). |
| `tests/fixtures/calculator-reference-traces.txt` | Key sequences recorded on the reference calculator. The calculator is tested against every one. |

## What is verified, and what is not
- **Calculator:** reproduces all 110 recorded sequences from the reference calculator, including displays such as `(Infinity)`, `Math Error`, `(2i)` and `(-3)`.
- **Exam rules:** each rule set records whether it came from the year's own paper, from the 2027 reference (fallback, labelled unverified for that year), or, later, from an official brochure.
- **Navigation:** four edge behaviours could not yet be confirmed on the reference. They are configurable (`NavConfig` in `src/domain/attempt.ts`) and listed in `docs/PLAN.md`.
- **Worked solutions:** unofficial. The official key always decides the score, and any disagreement is flagged, never silently corrected.

## Deployment
Push the repository to GitHub and import it in Vercel (framework preset: Next.js). No settings or secrets are needed. Full step-by-step instructions arrive with Phase 6.
