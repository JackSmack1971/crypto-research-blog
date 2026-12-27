// L.2: browser half of the design lint (spec section 11, IMN-003 to IMN-011).
// Every finding reads "RULE route detail"; one test per route reports them all.
import { readFileSync } from "node:fs";
import { expect, test, type Page } from "@playwright/test";
import {
  badgeDisplay, chartFindings, headerFindings, imageFindings, linkFindings, reflowFindings,
  tableFindings, templateFindings, typeFindings,
} from "./design-lint-rules";

const DESKTOP = { width: 1440, height: 900 };
const PHONE = { width: 390, height: 844 };
const NARROW = { width: 320, height: 844 };

const articles = new Set(
  (JSON.parse(readFileSync("content/articles.json", "utf8")) as { slug: string }[])
    .map((article) => `/${article.slug}/`),
);
// The build writes the sitemap; playwright.config.ts builds dist/ before serving it,
// but test titles are collected earlier, so the routes come from a built dist/.
const routes = [...new Set(["/", ...[...readFileSync("dist/sitemap.xml", "utf8")
  .matchAll(/<loc>([^<]+)<\/loc>/g)].map((match) => new URL(match[1]).pathname)])];

async function load(page: Page, route: string, viewport: { width: number; height: number }): Promise<void> {
  await page.setViewportSize(viewport);
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto(route, { waitUntil: "networkidle" });
  // assets/charts.js re-measures on the frame after fonts are ready.
  await page.evaluate(async () => {
    await document.fonts.ready;
    await new Promise((done) => requestAnimationFrame(() => requestAnimationFrame(done)));
  });
}

const report = (route: string, findings: string[]) =>
  expect(findings, `${route}\n${findings.join("\n")}`).toEqual([]);

test.describe("design lint @1440", () => {
  for (const route of routes) {
    test(`IMN-003 to IMN-005, IMN-009 ${route}`, async ({ page }) => {
      await load(page, route, DESKTOP);
      const images = await imageFindings(page);
      if (!articles.has(route)) return report(route, images);
      await expect(page.locator("body")).toHaveClass(/\bcr-article\b/);
      report(route, [
        ...await linkFindings(page),
        ...await typeFindings(page, "36px"),
        ...await templateFindings(page),
        ...images,
      ]);
    });
  }
});

test.describe("design lint @390 and @320", () => {
  for (const route of routes) {
    test(`IMN-004, IMN-006 to IMN-008, IMN-010 ${route}`, async ({ page }) => {
      await load(page, route, PHONE);
      const findings = [
        ...await typeFindings(page, "28px"),
        ...await chartFindings(page),
        ...await tableFindings(page),
        ...await headerFindings(page),
        ...await reflowFindings(page, PHONE.width),
      ];
      await load(page, route, NARROW);
      findings.push(...await reflowFindings(page, NARROW.width));
      report(route, findings);
    });
  }
});

// IMN-011 is a post-deploy check in the spec: set IMN_LIVE_URL to run it against a deployed site.
// Deviation from the spec: the free Netlify plan cannot remove the badge, so the check fails
// only if the badge is visible, not merely present in the DOM.
test("IMN-011 live site shows no hosting badge", async ({ page }) => {
  const live = process.env.IMN_LIVE_URL;
  test.skip(!live, "IMN_LIVE_URL is not set");
  await page.setViewportSize(PHONE);
  await page.goto(live!, { waitUntil: "networkidle" });
  await expect(page.locator("iframe#nl-badge-frame")).toBeHidden();
});

// Before deploy (checklist L.2), prove the stylesheet hides the badge.
test("IMN-011 stylesheet carries the badge rule", () => {
  expect(readFileSync("assets/design-system.css", "utf8"))
    .toMatch(/#nl-badge-frame[^{}]*\{[^}]*display:\s*none/);
});

const pageTypes = ["/", [...articles][0], "/topics/bitcoin/", "/about/", "/404.html"];
for (const route of pageTypes) {
  test(`IMN-011 hosting badge is hidden ${route}`, async ({ page }) => {
    // The 404 uses canonical asset URLs; serve the local build of them.
    const site = (JSON.parse(readFileSync("site.json", "utf8")) as { url: string }).url.replace(/\/$/, "");
    await page.route(`${site}/design-system.css`, (request) => request.fulfill({ path: "dist/design-system.css" }));
    await load(page, route, PHONE);
    expect(await badgeDisplay(page), route).toBe("none");
  });
}
