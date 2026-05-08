import { test, expect } from '@playwright/test';
/*
  test -> test case
  page -> browser page
  goto -> open URL
  expect -> validation
    expect(locator h1 tag).toHaveText("Welcome to Google");
    <h1>Welcome to Google</h1>
*/
test('Open Google and Verify Title', async ({ page }) => {
  await page.goto('https://www.google.com');

  // Expect a title "to contain" a substring.
  await expect(page).toHaveTitle(/Google/);
});
