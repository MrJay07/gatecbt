import { expect, test } from "@playwright/test";
import { signInAndBegin, submitAndOpenResult } from "./helpers";

test("a topic test: built from chosen topics, shows each question's source, submits early, analyses by topic", async ({ page }) => {
  await page.goto("/");
  const setup = page.locator("section", { has: page.getByRole("tab", { name: "Topic test" }) });
  await setup.getByRole("checkbox", { name: /^Mine Ventilation \(\d+\)$/ }).check();
  await setup.getByRole("spinbutton", { name: "Number of questions" }).fill("5");
  await expect(setup.getByText(/5 questions · \d+ marks · \d+ min/)).toBeVisible();
  await setup.getByRole("button", { name: "Start test" }).click();

  await signInAndBegin(page);
  await expect(page.getByText(/GATE \d{4} · MN Q\.\d+/).first()).toBeVisible();
  // practice tests can always be submitted
  await expect(page.getByRole("button", { name: "Submit", exact: true })).toBeEnabled();
  await submitAndOpenResult(page);
  await expect(page.getByText("Practice test · not an official paper")).toBeVisible();
  await expect(page.getByRole("heading", { name: "Topic-wise (GATE 2027 MN syllabus)" })).toBeVisible();
  await expect(page.getByRole("cell", { name: "Mine Ventilation", exact: true }).first()).toBeVisible();
});

test("the full pattern test has the GATE 2027 composition", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("tab", { name: "Full pattern test" }).click();
  await expect(page.getByText("65 questions · 100 marks · 180 min")).toBeVisible();
  await page.getByRole("button", { name: "Start test" }).click();
  await page.getByRole("button", { name: "Sign In" }).click();
  await page.getByRole("button", { name: "Next >" }).click();
  await expect(page.getByText(/This test has 65 questions for a total of 100 marks/)).toBeVisible();
});

test("the question bank: search across years, answers hidden until asked, worked solution shown", async ({ page }) => {
  await page.goto("/bank?year=all&topic=all&q=shuttle%20car");
  await expect(page.getByText(/^\d+ questions$/)).toBeVisible();
  const first = page.locator("article").first();
  await expect(first.getByText("Official key:")).toHaveCount(0);
  await first.getByRole("button", { name: "Show answer and solution" }).click();
  await expect(first.getByText("Official key:")).toBeVisible();
  await expect(first.getByText("Worked solution", { exact: true })).toBeVisible();
  await expect(first.locator(".katex").first()).toBeVisible();
});

test("the expert-review page records and clears a decision in this browser", async ({ page }) => {
  await page.goto("/review");
  await expect(page.getByText("0 decisions recorded in this browser")).toBeVisible();
  await page.getByRole("button", { name: "Confirm this topic" }).first().click();
  await expect(page.getByText("1 decision recorded in this browser")).toBeVisible();
  await expect(page.getByRole("button", { name: "Export decisions" })).toBeEnabled();
  await page.getByRole("button", { name: "Undo" }).click();
  await expect(page.getByText("0 decisions recorded in this browser")).toBeVisible();
});
