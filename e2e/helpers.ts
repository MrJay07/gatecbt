import { expect, type Page } from "@playwright/test";

/** From the exam login screen to the first question: sign in, read both instruction pages, agree, begin. */
export async function signInAndBegin(page: Page) {
  await page.getByRole("button", { name: "Sign In" }).click();
  await page.getByRole("button", { name: "Next >" }).click();
  await page.getByRole("checkbox").check();
  await page.getByRole("button", { name: "I am ready to begin" }).click();
  await expect(page.getByRole("timer")).toBeVisible();
}

/** From the exam screen through summary, confirmation and completion to the result page. */
export async function submitAndOpenResult(page: Page) {
  await page.getByRole("button", { name: "Submit", exact: true }).click();
  await page.getByRole("button", { name: "Yes" }).click();
  await page.getByRole("button", { name: "OK" }).click();
  await page.getByRole("button", { name: "Exit Exam" }).click();
  await expect(page).toHaveURL(/\/result\?id=/);
}

/** Start the full GATE paper of a year from the home page, with early submit allowed. */
export async function startYearPaper(page: Page, year: number) {
  await page.goto("/");
  await page.getByText("Allow submitting full papers and full pattern tests before the time ends.").click();
  await page.getByRole("row", { name: new RegExp(`^${year}\\b`) }).getByRole("button", { name: "Start" }).click();
  await expect(page).toHaveURL(/\/exam\?id=/);
}
