import AxeBuilder from "@axe-core/playwright";
import { expect, type Page, test } from "@playwright/test";
import { startYearPaper, submitAndOpenResult } from "./helpers";

/** Automated accessibility check (axe, WCAG 2 A and AA rules): no critical or serious violations. */
async function expectAccessible(page: Page, name: string) {
  const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]).analyze();
  const bad = results.violations.filter((v) => v.impact === "critical" || v.impact === "serious");
  const summary = bad.map((v) => `${v.id} (${v.impact}): ${v.help} — ${v.nodes.slice(0, 3).map((n) => n.target.join(" ")).join(" | ")}`);
  expect(summary, `${name}: accessibility violations`).toEqual([]);
}

test("home, question bank, history and review pages", async ({ page }) => {
  for (const [path, name] of [
    ["/", "home"],
    ["/bank?year=2026&topic=Mine%20Ventilation", "question bank"],
    ["/history", "history"],
    ["/review", "review"],
  ] as const) {
    await page.goto(path);
    await page.waitForLoadState("networkidle");
    await expectAccessible(page, name);
  }
});

test("exam screens and the result page", async ({ page }) => {
  await startYearPaper(page, 2023);
  await expectAccessible(page, "login");
  await page.getByRole("button", { name: "Sign In" }).click();
  await expectAccessible(page, "general instructions");
  await page.getByRole("button", { name: "Next >" }).click();
  await expectAccessible(page, "paper instructions");
  await page.getByRole("checkbox").check();
  await page.getByRole("button", { name: "I am ready to begin" }).click();
  await expect(page.getByRole("timer")).toBeVisible();
  await expectAccessible(page, "exam");
  await submitAndOpenResult(page);
  await page.waitForLoadState("networkidle");
  await expectAccessible(page, "result");
});
