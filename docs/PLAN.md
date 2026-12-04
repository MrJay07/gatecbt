# GATE Mining Engineering (MN) CBT — Build Plan

Status: **approved 2026-12-03**, with recommended decisions D1–D4. **All phases (1–6) complete 2026-12-04**: all 20 papers are playable as full-year tests, plus topic, year + topic and full-pattern practice tests, a results dashboard and a results history; every question has a worked solution checked against its key; the question bank is browsable and searchable; an expert-review tool records corrections; deployment steps, CI and end-to-end, accessibility and phone-layout tests are in place. Going live needs only the GitHub push and Vercel import described in the README.

## Progress
| Phase | State | Notes |
|---|---|---|
| P1 Foundation | ✅ done | Schemas, 20 year rule sets + 2027 reference (with source quotes), scoring, NAT handling, timer, attempt state machine, test builder, calculator engine, validator. 157 unit tests; typecheck, lint and build pass. |
| P2 Exam UI | ✅ done | Login (removed later at your request), instructions (two pages; paper-specific page generated from the rule set), exam screen, palette and legend, section tabs with summaries, NAT keypad, calculator, Question Paper and Instructions pop-ups, summary → confirm → completed, basic result. Autosave on every action, resume after refresh with an absolute deadline, Back-button and reload guard. GATE 2026 imported: 65 exact snapshots and key read by position and cross-checked. Clicked through end to end in the browser. |
| P3 Question bank | ✅ done | All 20 papers imported: 1,335 questions in 1,411 exact snapshots (47 MB), with keys and topic tags. One general importer (`pipeline/import_paper.py`) handles four layouts, configured per year: text-layer "Q.n" columns, "Question Number" header lines (2015, 2017), scanned pages without OCR, and 2021's one-table-per-question scan. Common Data / Linked Answer paragraphs (2007–2013) are attached to every group member. Every crop was reviewed by eye against the source pages in two rounds. The first round found real defects, all fixed in the importer rather than by hand: watermarks pulling crops into the next question (2014, 2024), stem images dropped (2015) or sorted into the previous question (2020), misplaced label masks (2021), split Common Data paragraphs and a shifted page (2007–2010), and cut table borders, captions and answer blanks. The second round found no blockers; its few remaining edge cuts on skewed scans (2008 Q2, Q74; 2010 Q31) and some cosmetic extras were corrected with 17 reviewed per-question edge settings (`adjust` in the year's config), each checked against the source page. `npm test` now checks every year for crops that show another question's label or overlap a neighbouring question. |
| P4 Modes and results | ✅ done | Setup panel for topic, year + topic and full-pattern tests, with live counts of matching questions per topic (from a light catalog in `index.json`). Practice tests show each question's source paper and number, and their instructions list the marking of every year involved. Results dashboard: marks, score, accuracy and time; notes on non-evaluated, linked and marks-to-all questions; section-, topic- and year-wise tables; strongest and weakest topics (3+ evaluated questions); a filterable question review with the snapshot, your answer, the official key and its source. History page with a score-over-time chart, export and import of results as JSON (checked against a schema). 19 new unit tests, including checks on the real bank. Clicked through in the browser at desktop and phone width. |
| P5 Solutions | ✅ done | All 1,335 questions. 2007–2025 were solved by agents working from the snapshots alone, with no access to the key (`pipeline/solve/BRIEF.md`). Every number was re-computed by a script (`pipeline/solution-checks/`), and every answer was compared with the key by script. A second pass (`REVIEW.md`) covered every disagreement, marks-to-all, missing key, two-reading or low-confidence answer, plus a 10% sample of agreements; reviewers also checked the scanned keys against the key PDFs and found no transcription errors. Result: 1,271 agree, 28 disagree, 10 two readings, 13 marks to all, 13 no usable key (`docs/key-checks.md`). Two statutory figures were checked by the maintainer: CMR 2017 reg. 143(2) for 2019 Q11, confirmed. The other, 2024 Q15, could not be checked and is attributed to the key. Solution view in the results review and on the new `/bank` page (Markdown + KaTeX rendered at build time). |
| P5b Review and text | ✅ done | Text versions from the PDF text layer for the born-digital papers (699 questions, unverified; scanned papers still need transcription). Search in `/bank`. `/review` tool for a subject expert (topics, solutions, text, notes) with export, and `npm run review:apply` to apply decisions to the data with a review log. No expert review has been done yet. |
| P6 Ship | ✅ done | README: setup, testing, data import, and GitHub → Vercel deployment step by step. `.env.example` (no variables needed). Playwright end-to-end tests against the production build. They cover: a full paper (answer, resume after reload, submit, score, review with solution, history), submit lock, calculator, topic and pattern tests, bank search, review page, axe accessibility checks on every page (WCAG 2.1 AA: no serious or critical issues), and phone layout. GitHub Actions CI runs checks, build and the end-to-end tests. Accessibility fixes from axe: the CBT footer colour is slightly darker than the reference, for contrast; scrollable panels are focusable; the section switches are a button group; the review link is underlined. Phone fixes: the decorative side panel hides below 900 px, and on the exam screen the palette becomes a drawer that starts closed. |
| D1 brochures | ✅ applied 2026-12-04 (your approval) | 2015–2017 and 2019–2026 are now `brochure-confirmed`: 180 min, ⅓/⅔ for MCQ, 0 for NAT and MSQ, no MSQ partial credit. Each rule cites the brochure URL, archive copy, page and verbatim quote; `pipeline/apply_brochure_rules.py` reproduces it. **2017:** the brochure's ⅓/⅔ replace the printed −0.33/−0.66, which are kept in a note. **2018:** brochure lost, so it stays on the labelled 2027-reference fallback. Not stated in any brochure, so still the reference fallback for every year: whether answered-and-marked questions are evaluated, and the submit lock. |

**Bank size:** all 20 years take 47 MB of snapshots.
- **Encoding:** born-digital papers are lossless WebP. Scanned or raster papers (2007–2010, 2015, 2017, 2019–2021) are WebP at quality 92, because their pixels are already JPEG-compressed in the source PDF.
- **Hosting:** this size is fine for GitHub and Vercel. The snapshots are static files, so no image processing happens at request time.

**Navigation behaviours still to confirm on the reference.** They are configurable in `NavConfig` and currently set to the defaults below. They cannot be checked by automation: the reference opens its exam in a popup window, and opened any other way it stops with an error page (tried again in Phase 6). A person can check items 1–3 in a few minutes on the reference. Item 4 needs a full 180-minute wait.
1. Does Clear Response remove the saved answer immediately? (default: yes)
2. Does Previous save the selection? (default: no)
3. Where does Save & Next go from the very last question? (default: first question)
4. Is an unsaved selection kept when time runs out? (default: no)

How to check items 1–3 on the reference:
1. **Clear Response:** answer a question with Save & Next, go back to it from the palette, press Clear Response, then leave it from the palette. Grey or red means it removes the saved answer; green means it doesn't.
2. **Previous:** select an option without saving, then press Previous. Green on that question means Previous saves the selection.
3. **The very last question:** on the last question of the last section, press Save & Next and note where you land.

**Not replicated on purpose:** the reference pauses the exam when its window is inactive or hidden, and tiles a candidate-ID watermark across the screen. Both are proctoring features.

Companion files:
- [`reference-cbt-notes.md`](reference-cbt-notes.md): what I observed by clicking through the reference mock test (layout values, question states, navigation rules, calculator layout and behaviour).
- [`source-survey.md`](source-survey.md): per-year findings from reading every page of all 20 papers and 19 answer keys.
- `../sources/survey/MN<year>.json`: per-question index for every year (no question text yet; provisional, unverified).

---

## 1. What I verified, and the limits

### Reference mock test (opened and clicked through)
- It is the official **"MN Mining Engineering Mock"** (GATE 2027 header).
- **Flow:**
  1. Click-only login: the candidate name and system number are prefilled.
  2. General Instructions.
  3. Paper-specific instructions and a declaration checkbox, then "I am ready to begin".
  4. The exam.
  5. Exam Summary table, with Yes/No.
  6. A second confirmation, with OK/Cancel.
  7. "Successfully completed" exit page. **No score card is shown.**
- **Pattern stated there (GATE 2027):** 180 minutes; 65 questions for 100 marks. GA has 5 one-mark and 5 two-mark questions. MN has 25 one-mark and 30 two-mark questions. Within each section the 1-mark questions come first.
- **Marking stated there:** wrong MCQ answers lose ⅓ (1-mark) or ⅔ (2-mark). MSQ and NAT have no negative marks. Answered & marked-for-review questions are evaluated.
- **Navigation verified by clicking:**
  - Save & Next saves and moves on (green). Mark for Review & Next marks the question purple, or purple with a tick if it has an answer.
  - Clicking a palette number **discards an unsaved answer**. The first visit to a question turns it red (Not Answered). "Previous" appears from Q2 onward.
- **Submit:** the Submit button is **disabled for the whole 180 minutes**, with a tooltip counting down. The exam auto-ends at zero.
- **Calculator:** I recorded all 66 controls with their positions and colours. Behaviour I checked:
  - Precedence and parentheses work.
  - Functions and unknown results: `sind(30)` gives `0.49999999999999994`; `tan 90°` gives `Math Error`; `5/0` gives `(Infinity)`; `√-4` gives `(2i)`; negative results show as `(-3)`; 50%2 = 1.
  - Memory MS/MR works; M+ and M- I could not test.
  - It is mouse-only: keyboard operation is disabled.
- **Not testable in this mock:** the keyboard-shortcut menu (switched off there).

### Source papers and answer keys (Google Drive, public link)
- Your link had lost a hyphen at the line break. The working folder ID is `1ja-pSJSGbGqkkdtuBWB8BVu4rV4RCiSw`.
- The folder holds **20 papers (2007–2026)** and **19 keys**. **There is no 2015 key file**, but the 2015 paper PDF marks every answer itself (green tick on the MCQ option, "Correct Answer" for NAT). I checked this myself.
- **1,335 questions in total; 356 have a figure or table.** For each year: question count, types, marks, figure questions, key coverage and data problems are in `source-survey.md`.
- **Pattern changes across years** (from the papers themselves):
  - **2007–08:** 85 questions, 150 marks. Wrong answers lose 0.25 / 0.5; linked-answer pairs.
  - **2009:** 60 questions, 100 marks, ⅓ / ⅔.
  - **2010–13:** 65 questions, General Aptitude (GA) added. Linked and common-data pairs.
  - **2012–13:** first numerical-answer (NAT) questions.
  - **2014 onward:** online exam, many NAT questions, no linked pairs.
  - **2025–26:** one multiple-select (MSQ) question each.
  - **Question order:** GA comes **last** in 2010–2013 and 2017, and **first** in the other years. MN numbering **restarts at 1** in 2014, 2016, 2018 and 2019–2021.
- **Rules not stated in the supplied papers:**
  - Neither duration nor negative marking is stated: **2016, 2018, 2019, 2020, 2022, 2023, 2024, 2025, 2026**. These PDFs have no instructions page.
  - Duration is not stated, though the marking is: 2015 and 2021.
  - I will **not** assume these. See Decision D1.
- **Answer-key problems found:**
  - Blank key cells: 2007 Q55–56, 2008 Q36 and Q59, 2009 Q50, and 2010 Q37, 43, 46, 47, 64, 65.
  - Key value not among the printed options: 2008 Q48, 2010 Q40.
  - Marks to all (MTA): 2011 (3), 2012 (7), 2013 (1), 2024 (1), 2026 (1).
  - Two alternative answers ("OR") in 2023 Q34 and 2026 Q50.
  - Possible key errors flagged by the agents (a non-expert check), **to be reviewed, not changed**: 2007 Q2, Q18, Q75; 2009 Q47; 2013 Q32 (units); 2014 MN Q1; 2020 MN Q33.
- **What can be extracted automatically:**
  - **Fully scanned, no text:** 2007, 2008, 2009, 2010, 2019, 2021. **Mostly images:** 2015, 2017, 2020.
  - **Digital PDFs:** they have text, but mathematics and symbols (₹, √, Greek letters, minus signs, exponents) come out garbled in 11–29 questions per paper.
  - **Answer-key text is wrong in places:** the extracted key text is misaligned in 2011, 2014, 2017, 2018, 2020 and 2026 (2026 page 2 would give wrong answers for Q40–65). **Every key value must come from the key's page image**, not its extracted text.
- **Automatic question cropping:** this works on digital PDFs. In 2026, all 65 question anchors were found. Some years need per-year tuning (2012 found 48/65).

### Syllabus
- I downloaded and read the GATE 2027 MN syllabus. It has **6 sections and 20 sub-areas** (for example "Mine Ventilation", "Mining Geology").
- **It does not include General Aptitude.** GA questions get a single tag, "General Aptitude", unless you supply the GA syllabus.
- Some old questions fall outside the 2027 syllabus (e.g. 2007 Q1, Q9, Q80–81; 2009 Q45). They get an explicit tag, "Not in 2027 syllabus".

---

## 2. Tech stack (decision + reasons)

Versions checked on npm today: next 16.5.0, react 19.3.1, tailwindcss 4.3.5, zod 4.6.7, katex 0.19.1, recharts 3.11.3, vitest 5.1.2, @playwright/test 1.65.2.

| Layer | Choice | Why |
|---|---|---|
| Framework | **Next.js 16 (App Router) + TypeScript (strict)** | Deploys to Vercel straight from GitHub with no configuration. Static pages for the bank; client components for the exam. Strict types protect the scoring logic. |
| Exam screen styling | **Hand-written CSS module** using the exact px and colour values measured from the reference | Copying the reference's measured values directly is the reliable way to get a close match. |
| Other pages | **Tailwind CSS 4** (setup, results, review) | Fast to build, responsive, and no lock-in to a component library. |
| Maths text | **KaTeX** | Renders transcribed formulas quickly, with no layout jumps. |
| Charts | **Recharts** (results only) | Small API that produces accessible SVG charts. |
| Schemas | **Zod**, shared by the import checks, the build step and the app | One definition of a valid question, key, figure or rule set, used everywhere. |
| Question bank | **JSON files in git** (`data/`) plus **WebP images** in `public/bank/` | The bank is read-only content. Git gives a reviewable history of every correction, Vercel serves it from its CDN for free, and there is no database to run or secure. |
| Attempts & results | **Browser storage** (versioned localStorage) plus JSON export and import | You asked for no login. Saving in the browser survives a refresh or a closed tab. Nothing leaves the device and no secrets are needed. |
| Import pipeline | **Python 3.12 + PyMuPDF**, run locally only | The best tool for rendering pages, reading text with coordinates, and cropping figures exactly. Already installed here. |
| Tests | **Vitest** (logic and components) + **Playwright** (full exam flow) | Scoring, the timer, the navigation state machine and the calculator are pure logic, so they can be unit-tested. Playwright then checks the whole click-through end to end. |

Deliberately left out: a database, authentication, a server API in production, and paid services. If you later want sync across devices, a Postgres store (Vercel Postgres or Neon) can sit behind the same `AttemptStore` interface without changing anything else.

---

## 3. Architecture

```
sources/                      ← NOT deployed
  manifest.json               Drive file IDs + SHA-256 of every PDF
  pdf/  (git-ignored)         downloaded by `npm run sources:fetch`
  survey/MN<year>.json        provisional per-question index (this survey)
pipeline/  (Python)           fetch → crop → keys → assemble → report
data/                         ← the question bank (reviewed via git)
  syllabus/mn-2027.json       taxonomy: 6 sections, 20 areas, GA, "Not in 2027 syllabus"
  rules/<year>.json           year-specific exam rules, each with a source reference + verification status
  papers/MN<year>.json        questions, keys, tags, figure refs, provenance
  solutions/MN<year>.json     worked solutions (unofficial), each with its check against the key
public/bank/MN<year>/         question snapshots + figure crops (WebP)
src/
  domain/                     pure TypeScript, no React: scoring, rules, test builder, attempt state machine, timer, calculator engine
  app/                        Next.js routes: / (setup) · /exam?id= · /result?id= · /history · later /bank · /review
  components/cbt/             faithful clone of the reference screens
  components/results/         dashboard
scripts/validate.ts           all data checks (also run in CI and before each build)
tests/                        Vitest unit tests + Playwright end-to-end tests
```

### Core data model (abridged)
```ts
Question {
  id: "MN2014-MN-37"; year; paperQno; section: "GA"|"MN"; displayNo;
  type: "MCQ"|"MSQ"|"NAT"; marks: 1|2;
  group?: { kind: "linked"|"common-data"; id; position };
  snapshot: Img[];            // exact crop(s) of the whole question from the PDF (authoritative display)
  figures: Img[];             // figure/table-only crops
  text?: { stem; options?; status: "unverified"|"machine-checked"|"human-verified"; method };
  key: { kind: "option"; value: "B" } | { kind: "options"; values: ["A","C"] }
     | { kind: "range"; alternatives: [{lo, hi}] } | { kind: "mta" } | { kind: "missing"; note }
     | { kind: "mismatch"; raw; note };
  keySource: { file; page; method: "image-read"|"text-layer"; status };
  tags: [{ section; area; confidence; status: "auto"|"reviewed" }] | "out-of-syllabus";
  flags: string[];            // e.g. "possible-key-error", "options-are-images", "needs-colour"
}
Img { src; sourcePdf; page; bbox; dpi; sha256 }
Solution {
  questionId; concept;                 // one line: the principle being tested
  steps;                               // Markdown + LaTeX: working, with intermediate values
  answer: {option}|{options}|{number, rounded}|{alternatives[]};
  keyCheck: "agrees"|"disagrees"|"ambiguous-key-accepts-both"|"key-missing"|"mta";
  keyNote?;                            // required when it disagrees or the key is missing/MTA
  commonMistakes?: string[]; concepts: string[];
  verification: { numericScript: boolean; secondPass: "agrees"|"differs"|null };
  author: "AI-prepared"; status: "draft"|"expert-reviewed"
}
RuleSet { year; durationMin; sections[]; order; mcqNegative{1,2}; msqNegative; natNegative;
          linkedSecondDependsOnFirst; markedAndAnsweredEvaluated; submitLockedUntilEnd;
          source: { kind: "paper"|"reference-2027"|"brochure"; ref; verified } }
```

### How questions are displayed (fidelity first)
Every question has an **exact snapshot** cropped from its official PDF: stem, options and figures, at a readable resolution, with page and bbox recorded.
- **Shown by default:** the snapshot is the default display and is always one click away. The answer controls (radio buttons or checkboxes labelled A–D, or the NAT keypad) sit below it, as in the reference.
- **Text version:** a typed text layer (stem and options in Markdown/LaTeX, with figure crops inline) is added gradually. It is shown only once its status is `human-verified`, or if you switch the setting "prefer transcribed text".
- **Benefits:** every year can be used immediately and nothing is paraphrased. Scanned years don't wait on retyping 1,335 questions.

---

## 4. The exam screens (clone of the reference)
- **Login:** none. A test opens directly on its instructions, as you asked (2026-12-04). The click-only sign-in screen that copied the reference was removed. The candidate name is still set on the setup page (stored locally) and shown on the exam screens.
- **Instructions:**
  - General Instructions use our own wording of the same rules, with the five palette symbols.
  - **Paper-specific instructions are generated from that year's rule set.** If a rule is unverified, the screen says so.
  - Declaration checkbox, then "I am ready to begin".
- **Exam layout:**
  - **Header:** dark sub-header with Instructions and Question Paper links, the group tab, the calculator icon, "Time Left : mm:ss".
  - **Sections:** section tabs with info icons and truncated names.
  - **Question header:** "Question Type" plus "Marks for correct answer | Negative Marks".
  - **Question area:** "Question No . N", scroll-to-bottom and scroll-to-top arrows, options with radio buttons (MCQ) or checkboxes (MSQ), and for NAT the virtual keypad: Backspace, 7–9 / 4–6 / 1–3 / 0 . -, ← →, Clear All. Physical number keys are accepted and letters blocked, as in the reference.
  - **Right panel:** candidate box, legend with counts for the current section, section header, "Choose a Question" grid with the five state shapes (drawn in CSS, not copied images) and status tooltips. The whole panel can collapse and expand.
  - **Bottom bar:** Mark for Review & Next, Clear Response, Previous, Save & Next, Submit.
- **Navigation:**
  - Exactly as verified: unsaved answers are discarded when you jump via the palette; Save & Next on the last question of a section goes to the next section; the first visit turns a question red.
  - The Question Paper modal shows stems only, the meta line, and the "timer is ticking" note.
- **Submit:**
  - Exam Summary table, then Yes/No, then OK/Cancel, then the completion page.
  - **"Exit Exam" opens our results page.** The reference has none; this is the one addition.
  - Submit works at any time by default. The reference's lock, which keeps Submit disabled until time ends, is an option the learner ticks. See Decision D2.
- **Calculator:**
  - A floating, draggable window with Help, minimise and close, and both displays.
  - The same 66-control grid with the same colours and the same evaluation behaviour, including the error and complex-number outputs and the "M" memory indicator.
  - Written from scratch, not copied, and unit-tested against every sequence I recorded.
- **Reliability:**
  - Every action autosaves the attempt to localStorage.
  - The timer counts down to a fixed **deadline**, so a refresh, a crash or a closed tab resumes with the correct time left. An expired attempt auto-submits on reopen.
  - A `beforeunload` warning appears before leaving mid-exam.
  - The Back button is intercepted.
- **Accessibility:**
  - Roles and labels follow the reference (tablist, tabs, status labels). Every control can be reached by Tab, with a visible focus ring.
  - Enter/Space activate controls; arrow keys move within options.
  - The calculator ignores typed digits (as in the reference), but its buttons stay keyboard-focusable.
- **Responsive:**
  - At ≥1024 px it matches the reference measurements.
  - Smaller screens: the palette becomes a drawer opened by the collapse tab, the calculator becomes a bottom sheet, and figures open full-screen with pinch-zoom.

---

## 5. Test modes (setup page)
1. **Year paper:** one year, 2007–2026, using **that year's own structure, order, duration and rules**. If anything for that year is incomplete or unverified, a badge says so: missing key items, unverified rules, or questions still unverified.
2. **Topic test:** choose syllabus sections or areas, optionally limited to a range of years, plus how many questions.
3. **Year + topic:** both filters together.
4. **Full pattern test:** 65 questions in the reference's **GATE 2027 pattern** (GA 5+5, MN 25+30, 180 min, 2027 marking), sampled from the whole bank. It is labelled "**Pattern-based practice paper — not an official paper**".
   - Excluded: questions with marks to all, missing keys or mismatched keys.
   - Common Data sets are kept together. Linked Answer pairs are left out, because the GATE 2027 pattern has none.
   - Questions out of the 2027 syllabus are excluded by default.

**Duration for modes 2–3:** there is no official rule for custom tests. The default is pro-rata, 180 min × marks ÷ 100, and it is clearly labelled as custom. You can change it.

**What topic tests draw from (modes 2–3):** only questions with a usable official key. Blank or mismatched keys cannot be scored, and a marks-to-all question gives full marks to everyone, so all three are left out. Common Data and Linked Answer sets always come whole, and a set is left out if any member has an unusable key. Out-of-syllabus questions appear only if you choose that bucket.

**Scoring for modes 2–4:** each question can be scored by **its own year's rules** or by the **2027 reference rules**. The results page shows which was used.

---

## 6. Scoring (rule-driven, no hard-coded exam rules)

| Situation | How it is scored |
|---|---|
| MCQ correct | + marks |
| MCQ wrong | − that rule set's penalty (0.25/0.5 for 2007–08; ⅓/⅔ where the source states it) |
| MCQ unanswered | 0 |
| MSQ | Full marks only if the selected options are exactly the key options; 0 otherwise; no negative marks |
| NAT | Correct if the typed number falls inside **any** key range, ends included (handles "OR" keys). Compared as numbers, not text; no negative marks |
| MTA | Full marks to everyone, attempted or not; shown as "MTA (official)" |
| `missing` or `mismatch` keys | **Not evaluated.** Left out of both score and maximum, and listed separately. Never guessed |
| Linked pair | Second question not evaluated if the first is wrong or unattempted, **only where that year's paper states this rule** (2008–2013). Its negative marking follows the paper |
| Answered & marked for review | Evaluated, as the reference states |

---

## 7. Results and analysis
- **Totals:** score out of the evaluable maximum, with the non-evaluated items shown. Also positive marks, negative marks, attempted / correct / wrong / unattempted, accuracy, time used, and time per question.
- **Section-wise table:** GA and MN.
- **Topic table:** questions, attempted, correct, marks obtained / possible, accuracy.
  - **Strongest and weakest** topics are named only where there are at least 3 evaluable questions. Below that, the topic is shown as "too few questions".
  - Untagged questions, low-confidence tags and out-of-syllabus questions get their own rows.
- **Year-wise table:** for multi-year tests.
- **Question review:**
  - Your answer, the official key and the key source (file and page).
  - The original snapshot, plus any flags.
- **History:** past attempts and a trend chart, stored on this device. Attempts can be exported and imported as JSON.
- **Not shown:** GATE score, rank or normalised marks. The source materials provide no data for them.

---

## 7a. Worked solutions (added at your request)
- **What each solution contains** (see the samples in [`solution-samples.md`](solution-samples.md)):
  - the concept, and the step-by-step working with intermediate values;
  - the final answer, rounded as the question asks;
  - for MCQs, why each wrong option is wrong;
  - common mistakes with the values they would produce;
  - a **key check** against the official key.
- **Where solutions appear:**
  - **Never during a test.**
  - After submission, on the results page's question review: your answer, the official key, then the worked solution (collapsible).
  - In a new "Bank" browse mode, where you can read questions and solutions by year or topic with no timer.
- **Labelling:** "Worked solution — unofficial (AI-prepared)". Solutions are not official GATE committee solutions.
- **How they are produced and checked:**
  1. Each question is solved from its original snapshot, independently of the key.
  2. Every numerical answer is re-computed by a script.
  3. The answer is compared with the official key:
     - **agrees**: the solution is published.
     - **disagrees**: flagged; the score still uses the official key, and the note explains both.
     - **key accepts two readings**: both readings are explained.
     - **key missing or MTA**: the solution is shown with that note.
  4. A second independent pass checks every disagreement and a random 10% of agreements.
  5. Status stays `draft` until you (or a subject expert) mark it `expert-reviewed` in `/review`.
- **Validation adds:**
  - every question has a solution, or is listed as "solution pending";
  - every `disagrees` has a `keyNote`;
  - every NAT answer has a numeric value.

---

## 8. Validation (`npm run validate`, also runs before every build and in CI)
- **Question counts:**
  - Number of questions per year versus its rule set.
  - Section and marks split adds up to the total marks.
  - Number sequence complete, with no duplicate IDs or snapshots.
- **Keys:**
  - Every question has a key record (`missing` is allowed but reported).
  - Key form matches the type: MCQ → one letter, MSQ → letters, NAT → numeric ranges with lo ≤ hi.
- **Images and tags:**
  - Every image path exists, and every snapshot carries page, bbox and the source PDF's SHA-256.
  - Every question has a tag or an explicit `out-of-syllabus`.
- **Rules and provenance:**
  - Every rule set records where it came from, and unverified rule sets are listed.
- **Report:** per year, **complete / incomplete** with reasons. The app reads the same report to show completeness badges.

---

## 9. Import and verification workflow
1. `sources:fetch`: downloads the PDFs by Drive file ID and checks their SHA-256.
2. `crop`:
   - **Digital PDFs:** finds the "Q.n" anchors and section headings to cut out each question region.
   - **Scanned PDFs:** uses per-question page boxes recorded in `pipeline/layout/MN<year>.json`.
   - **Figures:** cropped separately.
   - **Output:** each crop goes to WebP, with a **contact sheet** per year for visual checking.
3. `keys`: reads the keys from their **page images** into `data/papers`. The survey's key readings serve as a cross-check, and any disagreement is flagged.
4. `assemble`: merges crops, keys, tags (from the survey) and the rules into `data/papers/MN<year>.json`.
5. **`/review` page (local dev only):**
   - Shows the snapshot side by side with the key, tags, text and flags.
   - Lets you fix a tag, confirm a transcription, or note a key issue. Changes are written to `data/` through a dev-only API route.
   - You then commit, and Vercel redeploys.
   - In production, `/review` is read-only.
6. **Text layer:**
   - **Drafting:** digital years start from Unicode-aware PDF text. Garbled questions and scanned years are transcribed from the images.
   - **"machine-checked":** two independent passes agree.
   - **"human-verified":** only after you approve it in `/review`.

---

## 10. Delivery phases
| Phase | Delivers | What you can use at the end of it |
|---|---|---|
| **P1 Foundation** | Scaffold, schemas, rule sets, scoring engine, test builder, attempt state machine and timer, calculator engine. All with unit tests. | `npm test` passes; logic proven |
| **P2 Exam UI** | Instructions → exam → summary → confirm → exit (the click-only login was removed later at your request), plus calculator, Question Paper modal, persistence and resume. Built against **2026** first (digital and complete). | A full 2026 mock exam that runs locally |
| **P3 Bank, all 20 years** | Crops and snapshots, keys from page images, tags, provenance, validation report, completeness badges | Any year playable in snapshot mode; incomplete items clearly marked |
| **P4 Modes and results** | Topic, year + topic and pattern tests; results dashboard; history; export | The complete practice product |
| **P5 Solutions** | Worked solutions for all 1,335 questions, year by year (2026 backwards), with script checks and key-disagreement flags; solution view in results and Bank mode | Post-test review with explanations; a list of key disagreements for expert review |
| **P5b Review and text** | `/review` tool; text layer for the digital years first, then the scanned years | Progressively more human-verified text and expert-reviewed solutions |
| **P6 Ship** | README (setup, import, verify, tests, GitHub → Vercel), Playwright end-to-end tests, CI checks, responsive and accessibility pass | Live on Vercel |

P1–P4 make a working, honest app. P5 and P5b are the long tail: 1,335 questions to solve, transcribe and verify. Solutions can start in parallel with P2, because they only need the snapshots and keys.

---

## 11. Decisions I need from you
- **D1. Rules for years whose papers don't state them.** Duration and/or negative marking are unstated for 2015–2016 and 2018–2026. Options:
  - **(a) Recommended:** I look up the official GATE information brochure for each year on the organising IITs' websites, record the source URLs in `data/rules/`, and you approve.
  - (b) You send me the brochures.
  - (c) Apply the 2027 reference rules to those years, labelled "unverified for that year".
- **D2. Early submit.** The reference locks Submit for the full 180 minutes. Recommended:
  - **Full year papers and pattern tests:** keep the lock, with an optional "allow early submit" switch that is off by default.
  - **Changed 2026-12-04 at your request:** Submit now works at any time by default, and the lock is an opt-in "Lock Submit until the time ends, like the real exam" setting, remembered in the browser.
  - **Custom topic tests:** submit any time.
- **D3. Branding.** I'll copy the layout, colours and behaviour exactly, but **not** the GATE or IIT logos, or the "Organising Institute" banner. The header will read "GATE Mining Engineering (MN) — Practice CBT (unofficial)". This keeps it from passing as an official GATE site.
- **D4. Source PDFs.** Recommended: keep them out of git, and fetch them by Drive ID with checksums. Note that if the repository is public, the manifest exposes your Drive folder's file IDs.

## 12. Known blockers and unverified items (at plan time)
- **Rules:** ~~unstated rules for 2015–2016 and 2018–2026~~ resolved from the official brochures (D1), **except 2018**, whose brochure is lost. 2007 does not say how linked answers are scored.
- **Keys:**
  - **No 2015 key file:** answers come from the marks inside the 2015 paper PDF.
  - 11 blank key cells and 2 key/option mismatches (2007–2010).
  - **2012 Q26–30:** the instructions call them NAT, but the PDF prints four options for each.
  - **Possible key errors:** 7 flagged for an expert to check.
- **Content:**
  - Retyping the text of 6 fully scanned and 3 mostly-image years.
  - No GA syllabus, so GA has a single tag.
  - **Survey tags are unreviewed:** 280 of 1,335 (21%) are medium or low confidence.
- **Solutions are unofficial:** AI-prepared and `draft` until expert-reviewed. One disagreement with an official key is already found (2020 MN Q33); more will appear as all years are solved.
- **Repository location:** it is under OneDrive (`Desktop` is synced). `node_modules` and `.next` will sync too. A non-synced folder would build faster; I'll keep it where you asked unless you say otherwise.
