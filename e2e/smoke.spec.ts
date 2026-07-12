import { expect, test } from "@playwright/test";

test("the Proviso skeleton renders and exposes typed API health", async ({ page, request }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "Trade assurance, grounded in evidence" })).toBeVisible();
  await expect(page.getByText("Foundation skeleton")).toBeVisible();

  const response = await request.get("http://127.0.0.1:8000/health/live");
  expect(response.ok()).toBeTruthy();
  await expect(response.json()).resolves.toMatchObject({
    schema_version: "1.0",
    service: "proviso-api",
    version: "0.1.0",
    status: "ok",
  });
});
