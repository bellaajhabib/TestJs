import { test, expect } from '@playwright/test';

test('adds two numbers when the user clicks Calculate', async ({ page }) => {
  await page.goto('/');
  await page.getByLabel('First Number').fill('2');
  await page.getByLabel('Second Number').fill('3');

  await page.getByRole('button', { name: 'Calculate' }).click();

  const result = page.locator('#result');
  await expect(result).toBeVisible();
  await expect(result).toHaveText('Result: 5');
});
