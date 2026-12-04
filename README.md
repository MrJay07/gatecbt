# GATE Mining Engineering (MN) — Practice CBT (unofficial)

A computer-based test (CBT) practice app for GATE Mining Engineering, built from the official question papers and answer keys for 2007–2026. The screens follow the official GATE mock test closely. The app is unofficial and is not affiliated with GATE or any IIT.

> **Status: all phases (1–6) complete.** All 20 papers, 2007–2026, are playable as full-year tests, and practice tests can be built by topic, by year + topic, or in the full GATE 2027 pattern. 1,335 questions are shown as 1,411 exact snapshots of the official papers, with the official keys. Every question has a worked solution (unofficial, AI-prepared, checked against the key; see [`docs/key-checks.md`](docs/key-checks.md)). After each test a results dashboard shows section-, topic- and year-wise performance and a question-by-question review with the solutions; a history page tracks scores and exports or imports results. A question bank page browses and searches every question, and an expert-review page records corrections for a maintainer to apply. See [`docs/PLAN.md`](docs/PLAN.md) for the plan and progress, and [`docs/source-survey.md`](docs/source-survey.md) for what the source papers contain.

## Requirements
- Node.js ≥ 20.9 (developed on Node 26) and npm.
- Only for re-importing the papers: Python 3.12 with PyMuPDF, Pillow and numpy (`pip install -r pipeline/requirements.txt`). The app itself does not need Python.

No environment variables, database or accounts are needed (see [`.env.example`](.env.example)). Attempts are stored in the browser.

## Getting started
```bash
git clone <your repository URL> gate-mn-cbt
cd gate-mn-cbt
npm install
npm run dev
```
Open http://localhost:3000. On the home page:
- **Full paper:** pick a year and press Start.
- **Practice test:** build one in "Practice tests".
- **Browse:** open the question bank.

There is no sign-in: a test opens on its instructions, and the "I am ready to begin" button starts it. Each test opens with the reference CBT's two instruction pages: the general rules, then the paper's own marking rules and data notes.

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
npm run start        # serve the production build (after npm run build)
npm run test:e2e     # end-to-end, accessibility and phone-layout tests (Playwright; needs a build)
npm run report:key-checks              # regenerate docs/key-checks.md from data/solutions
npm run review:apply -- review.json    # apply an expert's exported review decisions to data/
```

## Testing and verification
- **`npm run check`:** runs, in order:
  - the TypeScript typecheck and ESLint;
  - the Vitest unit tests: scoring, rules, test builder, attempt state machine, calculator (110 recorded reference sequences), analysis, export/import, review, and the data itself;
  - the data validation.
- **Data tests:** they check every year's crops, masks and overlaps. They also confirm that every worked solution's "agrees" or "disagrees" really matches the official key, and that all solution maths typesets.
- **`npm run test:e2e`:** Playwright tests against the production build. Before the first run, install the browser once with `npx playwright install chromium`, then run `npm run build`. The tests cover:
  - a full paper end to end (answer, reload and resume, submit, score, review with the worked solution, history);
  - Submit available by default and the optional lock, and the calculator;
  - topic and pattern tests;
  - question-bank search;
  - the review page;
  - an axe accessibility check (WCAG 2.1 A and AA, no serious or critical issues) on every page, including the exam screens;
  - phone-sized layout, including the exam screen with its palette drawer.
- **CI:** [`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs install, `npm run check`, `npm run build` and the end-to-end tests on every push and pull request.

npm 11 holds back esbuild's optional install script. The project doesn't need it, so leave it unapproved.

`npm run dev` and `npm run build` first run `npm run bank`. That step publishes `data/` to `public/bank/data/` (generated and git-ignored) for the browser to load, including `index.json` with the syllabus and a light question catalog that the test-setup page counts and picks from.

## Importing the papers
```bash
pip install -r pipeline/requirements.txt              # PyMuPDF, Pillow, numpy
python -P pipeline/import_paper.py 2007 2008 … 2026   # needs sources/pdf/ (see sources/manifest.json)
python -P pipeline/import_paper.py 2014 --sheet       # also writes review contact sheets to pipeline/.cache/sheets/
```
For each year the importer writes `data/papers/MN<year>.json` and the snapshots in `public/bank/MN<year>/*.webp`. A snapshot is an exact crop of the official PDF, rendered at 200 dpi:
- **Born-digital papers** are stored as lossless WebP: 2011–2014, 2016, 2018 and 2022–2026.
- **Scanned or raster papers** are stored as WebP at quality 92, because their pixels are already compressed: 2007–2010, 2015, 2017 and 2019–2021.

A question is a single image unless it continues across a page break, or it belongs to a Common Data or Linked Answer group (2007–2013). Group members show the group's shared paragraph first.

**The only edit is to the paper's own question label.** The "Q.n" label is painted white, because the CBT shows its own numbering. Each image's metadata records the masked box.

**Settings and layouts.** Each year's settings are in `pipeline/config/MN<year>.json`. The importer handles four layouts:
- text-layer papers with a "Q.n" label column;
- papers that print a "Question Number : n" header line (2015, 2017);
- scanned pages, where lines are found from the image without OCR;
- 2021's one-table-per-question scan.

**What the importer stops on:**
- a crop's text does not start with the stem recorded in the survey;
- question labels are out of order, or a scanned page's question count differs from the survey;
- the key read from the key PDF disagrees with the survey's independent reading of the key image;
- type or marks disagree;
- a question has no region or no key row.

**Watermarks are ignored when sizing crops.** This covers diagonal watermark text, watermarks drawn as vector outlines, and page headers and footers.

**Crop boundaries.** A crop never extends past the start of the next question. Its padding stops at the neighbouring question.

**Manual corrections.** A few crop edges on skewed scans were corrected by hand after review, 17 in all. Each is listed under `adjust` in that year's config.

**Checks in `npm test`.** The tests confirm, for every year, that no crop contains another question's label and that no two questions' crops overlap. Every crop of all 20 years was also reviewed by eye against the source pages, in two rounds.

## Test modes
- **Full paper:** one year, 2007–2026, in that year's own structure, order, duration and marking. Missing keys and unstated rules are listed before the test starts.
- **Topic test:** choose syllabus topics (GATE 2027 MN syllabus, plus General Aptitude and a "not in the 2027 syllabus" bucket) and a range of years.
- **Year + topic:** choose topics and specific years.
- **Full pattern test:** 65 questions, 100 marks, 180 minutes, in the GATE 2027 section pattern (GA 5 + 5, MN 25 + 30), drawn at random from all papers and marked by GATE 2027 rules. It is labelled "not an official paper".

**Rules for practice tests:**
- Practice tests use only questions whose official key can be scored: no blank or mismatched keys, and no marks-to-all.
- Common Data and Linked Answer sets always come whole. The pattern test leaves out Linked Answer pairs, because the 2027 pattern has none.
- **Duration:** 180 min × marks ÷ 100 by default (a custom rule, since there is no official one), or a number of minutes you choose.
- **Marking:** each question by its own year's rules, or every question by GATE 2027 rules.
- **Submitting:** every test can be submitted at any time. To practise under the official CBT's rule, tick "Lock Submit until the time ends" on the home page. Submit then stays locked for full papers and pattern tests until the timer reaches zero, and the choice is remembered in the browser.
- **Source shown:** each question shows its source paper and number above it.

## Results and history
- **Score and summary:** marks out of the marks that could be evaluated, score %, accuracy (correct ÷ answered), and time used. Questions that were not evaluated, linked answers skipped under the paper's rule, and marks-to-all questions are listed by number.
- **Section, topic and year tables:** strongest and weakest topics are named only where a topic has at least 3 evaluated questions. Low-confidence tags and out-of-syllabus questions get their own rows.
- **Question review:** filter by result or topic, then open any question to see the original snapshot, your answer, the official key with its source file and page, the marks and the time spent.
- **No GATE score:** the app shows no GATE score, rank or normalised marks, because the source papers give no data for them.
- **History** (`/history`): every finished test with a score-over-time chart. Scores are recalculated from the current keys each time the page opens.
- **Export and import:** results can be exported as JSON and imported in another browser. Imported files are checked against a schema, and unfinished attempts are not exported.

## Worked solutions and the question bank
Each question has (or will have) a worked solution. It is labelled "Worked solution — unofficial (AI-prepared)", and the official key always decides the score. Solutions are shown only after a test, in the question review, and on the **question bank** page (`/bank`). The question bank lists every past question by year or topic, with no timer; the key and solution stay hidden until you ask.

**How a year's solutions are produced** (`pipeline/solve/`):
1. **Manifest:** `make_manifest.py` writes the solver's view of the paper: question ids, types, marks, groups and snapshot paths. It contains no answer key.
2. **Solving:** solvers follow [`pipeline/solve/BRIEF.md`](pipeline/solve/BRIEF.md). They work from the snapshots alone, without the key, and re-compute every number with a script. The scripts are kept in `pipeline/solution-checks/MN<year>/`.
3. **Checking against the key:** `merge_solutions.py` compares each answer with the official key by script. It queues a question for a second pass if:
   - the answer disagrees with the key;
   - the key is marks-to-all, blank or mismatched;
   - the key or the solution has two readings;
   - the solver had less than high confidence or left a note;
   - or it falls in a fixed 10% sample of agreements.
4. **Second pass:** a reviewer follows [`pipeline/solve/REVIEW.md`](pipeline/solve/REVIEW.md) and gives each queued question a verdict: confirmed, corrected, key disagreement, ambiguous, marks-to-all or key missing. Any non-agreement gets a neutral note.
5. **Writing:** `merge_solutions.py <year> --write` writes `data/solutions/MN<year>.json`.

**What each solution records:**
- whether the key was seen before solving;
- whether a script checked the numbers;
- the second-pass result.

**Rendering:** `npm run bank` renders the Markdown and LaTeX to HTML (KaTeX) at build time; raw HTML in a solution is dropped. The build fails if any maths does not typeset.

**Tests:** they check that every "agrees" really matches the key and every "disagrees" really differs.

**Where things stand:**
- **Solutions:** all 1,335 questions have one; 1,271 agree with the official key.
- **Exceptions:** 28 disagree with the key, 10 face a key that accepts two readings, 13 are marks to all, and 13 have no usable key. [`docs/key-checks.md`](docs/key-checks.md) lists each, with its note.
- **Seen the key before solving:** 98 solutions. These are the reviewer's corrections, the 2026 solutions written in Phase 2, and one question whose key the style reference showed. Each is marked in the app.
- **Expert review:** none yet; all solutions are drafts until a subject expert marks them.

**Question text.** For the born-digital papers (2011–2014, 2016, 2018, 2022–2026), `pipeline/extract_text.py` stores the text of each question from the PDF's own text layer, inside the question's crop and without the masked label. It does this for 699 questions.
- **Not stored:** 18 questions whose text did not start like the surveyed stem were left without text, rather than risk a mismatch.
- **Status:** the text is marked unverified, because formulas often extract imperfectly.
- **Where it appears:** in the question bank's search and in a "text version" under each question. The snapshot stays the authoritative display.
- **Scanned papers:** these (2007–2010, 2015, 2017, 2019–2021) have no text yet. Adding it needs a transcription pass.

**Expert review (`/review`).** A subject expert works through a year, by topic or by filter (for example "topic not yet reviewed" or "solution not agreeing with the key"), and records decisions:
- confirm or change the topic;
- mark the worked solution correct or needing correction;
- mark the text version as matching the printed question or not;
- add a note.

The decisions stay in the browser until exported. `npm run review:apply -- file.json` then:
- validates the file;
- applies the topics (status "reviewed"), solution status "expert-reviewed" and text status "human-verified";
- appends every decision, including corrections requested and notes, to `data/review-log.json`.

Nothing is applied if any decision is invalid.

## Where attempts are kept
Attempts are saved in the browser's `localStorage` on every click (`gatemn.v1.*` keys). A refresh or closed tab resumes the attempt, and the timer counts down to a fixed deadline, so time keeps running as it does in the real exam. Clearing site data deletes them. Nothing is sent to a server.

## How the data is organised
| Path | What it holds |
|---|---|
| `data/rules/MN<year>.json` | That year's exam rules: duration, sections and order, penalties, linked-answer rules. Each rule has a **verbatim quote and source**. Rules a paper does not state are left `null`. |
| `data/rules/GATE2027-reference.json` | Rules observed on the official GATE 2027 MN mock. They are the labelled fallback for unstated fields. |
| `data/syllabus/mn-2027.json` | GATE 2027 MN syllabus taxonomy (6 sections, 20 areas), copied verbatim. |
| `data/solutions/MN<year>.json` | Worked solutions (unofficial, AI-prepared), each checked against the official key. |
| `pipeline/solve/`, `pipeline/solution-checks/MN<year>/` | How the solutions were produced (briefs, manifest, merge) and the scripts that re-compute every number. |
| `docs/key-checks.md` | Generated list of every solution that does not simply agree with its key, with the note shown in the app. |
| `data/review-log.json` | Created by `npm run review:apply`: every applied expert decision, with reviewer and dates. |
| `data/papers/MN<year>.json` | The question bank: questions, official keys, topic tags and the original-image snapshots (page, crop box, masked label box, encoding). |
| `public/bank/MN<year>/` | The snapshots themselves (about 47 MB for all 20 years). |
| `pipeline/config/MN<year>.json` | Importer settings for each paper's layout. |
| `sources/manifest.json` | Drive file IDs + SHA-256 of every source PDF. The PDFs themselves (`sources/pdf/`) are git-ignored. |
| `sources/survey/` | Provisional per-question index from reading every page of every paper (no question text). |
| `tests/fixtures/calculator-reference-traces.txt` | Key sequences recorded on the reference calculator. The calculator is tested against every one. |

## What is verified, and what is not
- **Calculator:** reproduces all 110 recorded sequences from the reference calculator, including displays such as `(Infinity)`, `Math Error`, `(2i)` and `(-3)`.
- **Exam rules:** each rule set records whether it came from the year's own paper, from the 2027 reference (fallback, labelled unverified for that year), or, later, from an official brochure.
- **Navigation:** four edge behaviours could not be confirmed on the reference, because its exam opens only in a popup window that automation cannot drive. They are configurable (`NavConfig` in `src/domain/attempt.ts`). `docs/PLAN.md` lists the defaults, with a two-minute manual check for each of the first three.
- **Accessibility:** automated axe checks (WCAG 2.1 A and AA) find no serious or critical issues on any page. The CBT footer is a shade darker than the reference, so its text meets AA contrast.
- **Worked solutions:** unofficial and not yet expert-reviewed. Every one was solved, its numbers re-computed by script, compared with the key by script, and the doubtful ones given a second pass. The official key always decides the score, and every disagreement is flagged (28, listed in `docs/key-checks.md`), never silently corrected.
- **Official keys:** kept exactly as published.
  - 13 questions are "marks to all".
  - 11 questions in 2007–2010 have a blank key, and 2 have a key that matches none of the printed options. Those 13 are not scored and are listed in `npm run validate -- --verbose`, so 2007–2010 are marked incomplete.
- **2018 rules:** the 2018 brochure could not be found, so 2018 uses the labelled 2027-reference rules and is marked incomplete.
- **Topic tags:** assigned automatically to the GATE 2027 syllabus.
  - 1,064 tags are high confidence, 232 medium and 39 low.
  - None has been reviewed by a person yet. The medium- and low-confidence ones are listed by `npm run validate -- --verbose`, and the `/review` page filters them.

## Deployment (GitHub → Vercel)
The site is static: every page is prerendered, and the question bank is plain files under `public/`. Vercel's free tier is enough. No environment variables, database or secrets are needed.

1. **Create a GitHub repository.** On GitHub, create an empty repository; private works too.
2. **Push this project.** From the project folder:
   ```bash
   git remote add origin https://github.com/<you>/<repo>.git
   git push -u origin HEAD:main
   ```
   - `sources/pdf/` (the downloaded papers) stays out of git (`.gitignore`); the app does not need it.
   - The question images in `public/bank/` (about 47 MB) are committed and deploy with the site.
3. **Check CI.** On GitHub, open the Actions tab. The CI workflow should pass: checks, build and end-to-end tests.
4. **Import the repository into Vercel.**
   - Sign in at https://vercel.com, choose **Add New… → Project**, and import the repository.
   - Framework preset: **Next.js**. Keep the defaults:
     - install command `npm install`;
     - build command `npm run build` (it validates the data, publishes the bank and builds);
     - output: Next.js default.
   - Node.js version (Project Settings → General): 20.x or later; 24.x is what CI uses.
   - Environment variables: none.
5. **Deploy.** Vercel builds and gives the site a `*.vercel.app` address. Every later push to `main` redeploys, and every pull request gets a preview deployment.
6. **Check the live site.** Open the address and check that:
   - the home page lists the 20 papers;
   - a paper starts;
   - `/bank` shows questions with their worked solutions.
7. **Custom domain (optional).** Add one in Vercel under Project → Settings → Domains.

**Updating content:**
- **Data:** a change to `data/` (for example an applied expert review) or `public/bank/` goes live with the next push.
- **Re-importing papers:** this needs the source PDFs locally (`sources/manifest.json` lists their Drive IDs and checksums) and Python; see "Importing the papers".
