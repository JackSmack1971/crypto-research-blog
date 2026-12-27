// Each browser rule must report a failure on a page built to break it.
import { expect, test, type Page } from "@playwright/test";
import {
  badgeDisplay, chartFindings, headerFindings, imageFindings, linkFindings, reflowFindings,
  tableFindings, templateFindings, typeFindings,
} from "./design-lint-rules";

const ORIGIN = "http://fixture.test";

async function open(page: Page, body: string, bodyClass = "cr-article"): Promise<void> {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.route(`${ORIGIN}/**`, (request) => request.request().url().includes("assets/featured/")
    ? request.fulfill({
      contentType: "image/svg+xml",
      body: '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100"/>',
    })
    : request.fulfill({ contentType: "text/html; charset=utf-8", body: `<!doctype html><body class="${bodyClass}">${body}</body>` }));
  await page.goto(`${ORIGIN}/`);
}

const cases: [string, string, (page: Page) => Promise<string[]>, string?][] = [
  ["IMN-003", '<main><a href="/x">plain link</a></main>', linkFindings],
  ["IMN-004", '<main><h2 style="font-size:20px">Small</h2></main>', (page) => typeFindings(page, "28px")],
  ["IMN-005", "<p>White page</p>", templateFindings, "cr-article cr-dark"],
  ["IMN-006", '<div class="chart" style="min-width:540px">Wide chart</div>', chartFindings],
  ["IMN-007", '<table style="width:600px"><tr><td>a</td><td>b</td></tr></table>', tableFindings],
  ["IMN-008", "<main>No site bar</main>", headerFindings],
  ["IMN-009", '<img src="assets/featured/square.svg" alt="Square">', imageFindings],
  ["IMN-010", '<nav><a href="/x">x</a></nav><div style="width:800px">Wide</div>', (page) => reflowFindings(page, 390)],
];

for (const [rule, body, findings, bodyClass] of cases) {
  test(`${rule} reports a failure`, async ({ page }) => {
    await open(page, body, bodyClass);
    const found = await findings(page);
    expect(found.filter((finding) => finding.startsWith(rule)), found.join("\n")).not.toEqual([]);
  });
}

test("IMN-011 reports a visible hosting badge", async ({ page }) => {
  await open(page, "<p>No badge rule</p>");
  expect(await badgeDisplay(page)).not.toBe("none");
});
