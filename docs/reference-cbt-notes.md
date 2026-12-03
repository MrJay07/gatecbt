# Reference CBT observations (inspected 2026-12-03)

Source: https://cdn4.digialm.com//OnlineAssessment/index.html?585@@M507
sessionStorage.assessmentName = "MN Mining Engineering  Mock"; showCalculator = SCIENTIFIC; app version label 17.05.21 (login) / 17.07.00 (exam).
Header banner: "GRADUATE APTITUDE TEST IN ENGINEERING 2027 / Organizing Institute: INDIAN INSTITUTE OF TECHNOLOGY MADRAS" (official logos — do NOT copy).
Inspected at a 1366x768 viewport.

## Flow
1. Login (index.html): dark grey band, "System Name : C001" (yellow, large), notice text, "Candidate Name : John Smith" (yellow), "Subject : Mock Exam", avatar on right.
   Login card: user field prefilled "11111" (disabled), password prefilled (disabled), each with virtual-keyboard icon; blue full-width "Sign In" button. Footer bar "Version 17.05.21".
   -> Click-only sign-in (no credentials typed). Opens the exam in a fullscreen popup window.
2. Instructions page 1, "General Instructions" (iframe), right column shows avatar + candidate name. Bottom "Next >" button.
   Text items 1–21 (captured verbatim in session; summary):
   1 duration 180 minutes, countdown timer top-right; 2 auto-end at zero, no need to submit; 3 two panels;
   4 palette legend (5 symbols); 5 collapse/expand panel; 6 scientific calculator available;
   7 each question 1 or 2 marks, unattempted = 0; 8 scribble pad;
   9–14 sections: tabs at top left, Save & Next on last question of a section moves to first question of next section, free switching, section summary above palette;
   15 Save & Next; 16 Mark for Review & Next saves + marks; 17 clicking a palette number does NOT save current answer;
   18 MCQ & MSQ have 4 options; 19 MCQ: one correct, negative 1/3 (1-mark) and 2/3 (2-mark); radio buttons; click chosen option again or Clear Response to deselect;
   20 MSQ: one or more correct, no negative marking, checkboxes; 21 NAT: virtual numeric keypad, Clear Response clears.
3. Instructions page 2, "Other Important Instructions" -> "Paper-specific instructions":
   "65 questions for a total of 100 marks. 2 sections: General Aptitude (GA) for 15 marks and subject-specific section for 85 marks. Both compulsory."
   Table: GA 5×1-mark + 5×2-mark; Subject 25×1-mark + 30×2-mark. "The 1-mark questions are followed by the 2-mark questions in each section."
   Declaration checkbox (long text) + "< Previous" + "I am ready to begin" (disabled-looking until checked).
4. Exam (quiz.html) — see layout below.
5. Submit -> "Exam Summary" table: Section Name | No. of Questions | Answered | Not Answered | Marked for Review | Answered & Marked for Review (will also be evaluated) | Not Visited.
   Text: "Are you sure to submit this Group? Click 'Yes' to proceed; Click 'No' to go back." / "Dear Candidate, Once the Group is submitted, you cannot revisit and edit your responses." Buttons Yes / No.
6. Second confirm: "Dear Candidate, Thank you. Please note that, your Exam is about to be submitted. Click on 'OK' to proceed further. Are you sure to submit the exam?" OK / Cancel.
7. Exit page: "Dear Candidate, You have now successfully completed the Exam. Please click on the below button to exit." [Exit Exam]. No score card shown (displayScoreCard = 0).

## Exam rules observed (mockVar)
- time 10800 s (180 min). minSubmitTime = 10800 → Submit button DISABLED for whole exam; tooltip "Submit' button will be enabled after MM:SS (MM:SS)". Auto-submit at zero.
- Sections: General Aptitude (10 Q, all MCQ), MN Mining Engineering (55 Q: 27 MCQ, 1 MSQ, 27 NAT ("SA")). Numbering restarts at 1 in each section.
- Question header row: "Question Type: MCQ|MSQ|NAT" (left, bold); right: "Marks for correct answer: 2 | Negative Marks: 2/3" (NAT/MSQ show 0).
- isMarkedForReviewConsidered = YES (answered & marked is evaluated).
- Question pool differs between attempts (mock randomises).

## Layout @1366x768 (computed styles)
- #header 50px, white bg, bottom border 1px #7691a2, centered banner image.
- #sub-header 30px, bg #363636; left: exam name in yellow #f7f64e 12px; right: (i) "Instructions" and "Question Paper" links (white/bold 12px, icon circles).
- Row "#groups": group tab button "MN Mining Engineering (i)" bg #147eb3 white, radius 3px, 170×29, with small pointer under it; calculator icon (orange) at right of left column.
- Row: "Sections" label (bold #3e637e 13px) left; "Time Left : 179:42" right (14.4px #333).
- Section tabs: selected bg #147eb3 white bold 12px; unselected transparent with #147eb3 text; border 1px #c3c3c1; each with (i) info icon. Long names truncated with "...".
- Left column width 1116px; right column (#col2) 250px bg #f8fbff with candidate photo (94×101) + name.
- Right panel legend: Answered (green), Not Answered (red-orange), Not Visited (grey), Marked for Review (purple circle), Answered & Marked for Review (purple circle + green tick) "(will also be evaluated)". Legend shows per-section counts.
- Below legend: section name header bar (bg #147eb3-ish, white bold), "Choose a Question" subheader bg #e5f6fd bold 12px; palette grid 4 per row, buttons ~49×43, scrollable (nano scroller), auto-scrolls to current.
- Palette shapes (sprite): not visited = grey rounded square, dark text; not answered = red/orange shield (flat top, pointed bottom), white text; answered = green shield (pointed top, flat bottom), white text; marked = purple circle, white text; answered+marked = purple circle with small green check badge bottom-right. Tooltip on hover shows status ("Not Answered").
- Collapse tab: black vertical tab with ">" on the boundary between question area and palette; collapses right panel, question area goes full width; "<" tab on right edge restores.
- Question area: "Question No . N" bold, blue circular scroll-down arrow at right (scrolls to bottom; up arrow at bottom). Options: radio (MCQ) / checkbox (MSQ) on their own line above option text; no A/B/C/D labels. Candidate-ID watermark text tiled diagonally.
- NAT: text box (≈196px) + keypad below: [Backspace] / 7 8 9 / 4 5 6 / 1 2 3 / 0 . - / ← → / [Clear All]. Physical keyboard digits accepted, letters blocked.
- Bottom bar: left "Mark for Review & Next" (white, border #c8c8c8, radius 2, 193×39) and "Clear Response" (145×39); right "Previous" (only from Q2 onward) and "Save & Next" (bg #147eb3 white, 122×39). Right column: "Submit" (bg #147eb3, faded while disabled).
- Footer: bar "Version : 17.07.00" bg #5f7a8c-ish, white text.

## Question navigation behaviour (verified by clicking)
- Save & Next with selection → green; moves to next. First visit of a question marks it Not Answered (red) immediately.
- Mark for Review & Next with no answer → purple; with answer → purple + green tick.
- Selecting an option then clicking another palette number → answer DISCARDED, status stays Not Answered.
- Save & Next on last question of a section → first question of next section (per instructions).

## Question Paper view
- Modal with blue title bar "Question Paper" + "Close ×". Red/blue notice: "Note that the timer is ticking while you read this question paper. Close this page to return to answering the questions."
- Lists every section heading and each question "Q.1)" with stem (options hidden: showOptionInViewQP = 0) and meta line "Question Type: MCQ ; Marks for correct answer: 1 ; Negative Marks: 1/3".

## Calculator (id keyPad, 506×325, bg #dadada, inset shadow; draggable; title bar "Scientific Calculator" with [Help] button, minimise "_" and close "X")
Opened by orange calculator icon at the right end of the group row. Help toggles to "Calculator Instructions" panel with [Back].
Two displays: top = expression line (keyPad_UserInput1), second = current value/result (keyPad_OutputArea, right-aligned, default "0"). "M" indicator appears under displays when memory is non-empty.
Grid (x offset, button 39×25 unless noted, bg #f1f1f1; red #e74c3c for ←, C, +/-; green #2ecc71 for = spanning 2 rows):
 Row1 (y124): mod | (Deg ● / Rad ○ radios) | [three hidden slots] | MC | MR | MS | M+ | M-
 Row2 (y158): sinh | cosh | tanh | Exp | ( | ) | ← (82 wide) | C | +/- | sqrt
 Row3 (y188): sinh⁻¹ | cosh⁻¹ | tanh⁻¹ | log₂x | ln | log | 7 | 8 | 9 | / | %
 Row4 (y218): π | e | n! | logᵧx | eˣ | 10ˣ | 4 | 5 | 6 | * | 1/x
 Row5 (y248): sin | cos | tan | xʸ | x³ | x² | 1 | 2 | 3 | - | = (39×53, rows 5–6)
 Row6 (y278): sin⁻¹ | cos⁻¹ | tan⁻¹ | ʸ√x | ∛ | |x| | 0 (82 wide) | . | +
Behaviour (verified):
- Expression evaluation with precedence: 2+3*4 = 14; (2+3)*4 = 20; unbalanced "(" auto-closed on "=".
- Binary op after "=" continues from result ("14+1" → 15); digit after "=" starts a new calculation.
- Two operators in a row: the last replaces the previous (5+*2 → 5*2 = 10).
- Unary functions apply immediately to the current number and show in expression: "sind(30)" → 0.49999999999999994 (raw IEEE double, no rounding); "2+sqrt(9)" shows 3 then = gives 5; fact(5)=120.
- % : 50%2 = 1 (x% of y). mod: 17mod5 = 2. Exp: 2e+3 = 2000. xʸ: 2^10 = 1024. logᵧx: "8logxBasey2" = 3. ʸ√x: "27yroot3" = 3.
- Negative results shown in parentheses: "(-3)". 5/0 → "(Infinity)"; log(0) → "(-Infinity)"; 99999! → "(Infinity)"; tan(90°) → "Math Error"; sqrt(-4) → "(2i)" (complex support).
- Repeated "." ignored; leading zeros dropped. Default angle unit Degree.
- Help text limitations: keyboard operation disabled; factorial precise to 14 digits; log/hyperbolic precise to 5 digits; range 1e-323 to 1e308.
Not verified: MS/M+/M- arithmetic beyond MS→MR (M+ test failed due to my selector, not the app), drag bounds, minimise behaviour.

## Not observed / not available in this mock
- Keyboard-shortcut menu (Alt+/) did not open (shortcutMenuRequired=false).
- Score card / results — reference shows none.
