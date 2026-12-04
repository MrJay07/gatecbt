import { expect, type Page, test } from "@playwright/test";

/** On a phone the pages fit the screen: wide tables scroll inside their own boxes instead of the page. */
async function expectNoSideScroll(page: Page, name: string) {
  const { scroll, client } = await page.evaluate(() => ({ scroll: document.documentElement.scrollWidth, client: document.documentElement.clientWidth }));
  expect(scroll, `${name} is wider than the screen`).toBeLessThanOrEqual(client + 1);
}

test("home, question bank, history and review fit a phone screen", async ({ page }) => {
  for (const [path, name] of [
    ["/", "home"],
    ["/bank?year=2026&topic=Mine%20Ventilation", "question bank"],
    ["/history", "history"],
    ["/review", "review"],
  ] as const) {
    await page.goto(path);
    await page.waitForLoadState("networkidle");
    await expectNoSideScroll(page, name);
  }
});

test("a practice test works on a phone: instructions, question, palette drawer", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("checkbox", { name: /^Mine Ventilation \(\d+\)$/ }).check();
  await page.getByRole("button", { name: "Start test" }).click();
  await page.getByRole("button", { name: "Sign In" }).click();
  // nothing covers the instruction buttons (the candidate panel is hidden on a narrow screen)
  await page.getByRole("button", { name: "Next >" }).click();
  await page.getByRole("checkbox").check();
  await page.getByRole("button", { name: "I am ready to begin" }).click();
  await expect(page.getByText("Question No . 1")).toBeVisible();
  // the palette is a drawer: closed at first, opened from its tab, closed again after choosing a question
  await expect(page.getByRole("complementary", { name: "Question palette" })).toBeHidden();
  await page.getByRole("button", { name: "Show question palette" }).click();
  await page.getByRole("button", { name: /^Question 2,/ }).click();
  await expect(page.getByText("Question No . 2")).toBeVisible();
  await expect(page.getByRole("complementary", { name: "Question palette" })).toBeHidden();
  await expectNoSideScroll(page, "exam");
});
