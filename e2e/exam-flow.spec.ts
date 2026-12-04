import { expect, test } from "@playwright/test";
import { signInAndBegin, startYearPaper, submitAndOpenResult } from "./helpers";

test("a full paper end to end: answer, resume after reload, submit, score, review with worked solution", async ({ page }) => {
  await startYearPaper(page, 2026);
  await signInAndBegin(page);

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

test("the submit lock holds for a full paper unless early submit is allowed", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("row", { name: /^2025\b/ }).getByRole("button", { name: "Start" }).click();
  await signInAndBegin(page);
  await expect(page.getByRole("button", { name: "Submit", exact: true })).toBeDisabled();
});

test("the calculator works on the exam screen", async ({ page }) => {
  await startYearPaper(page, 2024);
  await signInAndBegin(page);
  await page.getByRole("button", { name: "Open calculator" }).click();
  const calc = page.getByRole("dialog", { name: "Scientific Calculator" });
  for (const k of ["7", "Multiply", "6", "Equals"]) await calc.getByTitle(k, { exact: true }).click();
  await expect(calc.getByRole("textbox", { name: "Result" })).toHaveValue("42");
});
