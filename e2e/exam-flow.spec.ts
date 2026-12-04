import { expect, test } from "@playwright/test";
import { readInstructionsAndBegin, startYearPaper, submitAndOpenResult } from "./helpers";

test("a full paper end to end: answer, resume after reload, submit, score, review with worked solution", async ({ page }) => {
  await startYearPaper(page, 2026);
  // no sign-in screen: the test opens on its instructions
  await expect(page.getByRole("button", { name: "Sign In" })).toHaveCount(0);
  await expect(page.getByRole("heading", { name: "General Instructions" })).toBeVisible();
  await readInstructionsAndBegin(page);

  // GATE 2026 GA Q.1: the official key is (D)
  await expect(page.getByText("Question No . 1")).toBeVisible();
  await page.getByRole("radio", { name: "Option D" }).check();
  await page.getByRole("button", { name: "Save & Next" }).click();
  await expect(page.getByText("Question No . 2")).toBeVisible();

  // a reload resumes the attempt where it stopped, with the answer kept
  await page.reload();
  await expect(page.getByText("Question No . 2")).toBeVisible();
  await expect(page.getByRole("button", { name: /Question 1, Answered/ })).toBeVisible();

  await submitAndOpenResult(page);
  await expect(page.getByRole("heading", { name: /GATE 2026 Mining Engineering \(MN\) — result/ })).toBeVisible();
  await expect(page.getByText("Official paper · GATE 2026")).toBeVisible();
  // one correct 1-mark answer: 1 mark of 100
  await expect(page.getByText("/ 100", { exact: false }).first()).toBeVisible();

  // question review: the answered question shows the official key and the worked solution with typeset maths
  const review = page.locator("#review");
  await review.getByRole("button", { name: "Correct (1)" }).click();
  await review.getByRole("button", { name: "Show question" }).first().click();
  await expect(review.getByText("Official key", { exact: true })).toBeVisible();
  await review.getByText("Worked solution (unofficial)").click();
  await expect(review.getByText(/Agrees with the official key/)).toBeVisible();

  // the result is listed in the history and can be exported
  await page.goto("/history");
  await expect(page.getByRole("cell", { name: /GATE 2026 Mining Engineering/ })).toBeVisible();
  await expect(page.getByRole("button", { name: "Export all results" })).toBeEnabled();
});

test("Submit works at any time by default; the optional lock keeps it disabled until time ends", async ({ page }) => {
  await startYearPaper(page, 2025);
  await readInstructionsAndBegin(page);
  await expect(page.getByRole("button", { name: "Submit", exact: true })).toBeEnabled();

  // the learner chooses the real exam's rule: it applies to tests started afterwards, and is remembered
  await page.goto("/");
  const lock = page.getByRole("checkbox", { name: /Lock Submit until the time ends/ });
  await lock.check();
  await page.reload();
  await expect(lock).toBeChecked();
  await page.getByRole("row", { name: /^2024\b/ }).getByRole("button", { name: "Start" }).click();
  await readInstructionsAndBegin(page);
  const submit = page.getByRole("button", { name: "Submit", exact: true });
  await expect(submit).toBeDisabled();
  await expect(submit).toHaveAttribute("title", /enabled after/);
});

test("the calculator works on the exam screen", async ({ page }) => {
  await startYearPaper(page, 2024);
  await readInstructionsAndBegin(page);
  await page.getByRole("button", { name: "Open calculator" }).click();
  const calc = page.getByRole("dialog", { name: "Scientific Calculator" });
  for (const k of ["7", "Multiply", "6", "Equals"]) await calc.getByTitle(k, { exact: true }).click();
  await expect(calc.getByRole("textbox", { name: "Result" })).toHaveValue("42");
});

test("an attempt saved at the old sign-in screen reopens on the instructions", async ({ page }) => {
  await startYearPaper(page, 2022);
  const id = new URL(page.url()).searchParams.get("id")!;
  // rewrite the stored attempt as an older version of the app would have saved it
  await page.evaluate((attemptId) => {
    const key = `gatemn.v1.attempt.${attemptId}`;
    const rec = JSON.parse(localStorage.getItem(key)!);
    localStorage.setItem(key, JSON.stringify({ ...rec, uiPhase: "login" }));
  }, id);
  await page.reload();
  await expect(page.getByRole("heading", { name: "General Instructions" })).toBeVisible();
  await readInstructionsAndBegin(page);
});
