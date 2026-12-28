import { execFileSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { expect, test, type Page } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

type Article = { slug: string; title: string; date: string; topic: string; assets: string[]; research_type: string };
const articles = JSON.parse(readFileSync("content/articles.json", "utf8")) as Article[];
const routes = ["/", ...articles.map((article) => `/${article.slug}/`), "/404.html"];
const widths = [320, 390, 768, 1024, 1440];
const homepageWidths = widths;
const snapshotWidths = [390, 768, 1440];
const visualTargets = [
  ["home", "/"],
  ["bitcoin-buying-imbalance", "/bitcoin-buying-imbalance/"],
  ["venice-ai-privacy", "/venice-ai-privacy/"],
  ["aero-at-0-68", "/aero-at-0-68/"],
];
const homepageBaselineSlugs = new Set([
  "bitcoin-rebound-spot-demand",
  "bitcoin-selloff-leverage",
  "solz-launch-investigation",
  "bitcoin-holding-up",
  "aero-at-0-68",
  "bitcoin-buying-imbalance",
  "weft-first-week",
  "virtual-alpha-risk",
  "rune-quiet-repricing",
  "pyth-revenue-unlock",
  "venice-ai-privacy",
  "crypto-buybacks",
]);

type KnownDefects = {
  notes: string;
  horizontalOverflow: { route: string; width: number; overflow: number }[];
  accessibility: { route: string; id: string; impact: string; target: string }[];
};

const known = JSON.parse(readFileSync("tests/fixtures/known-defects.json", "utf8")) as KnownDefects;
const knownAxe = new Set(known.accessibility.map((item) => `${item.route}|${item.id}|${item.target}`));
const knownOverflow = new Set(known.horizontalOverflow.map((item) => `${item.route}|${item.width}`));

async function prepare(page: Page, route: string): Promise<void> {
  if (route === "/404.html") {
    // The 404 deliberately uses canonical URLs at arbitrary request depths.
    // Preview its locally built assets, not whatever is currently in production.
    const site = JSON.parse(readFileSync("site.json", "utf8")) as { url: string };
    for (const asset of ["design-system.css", "favicon.svg", "feed.xml"]) {
      await page.route(`${site.url.replace(/\/$/, "")}/${asset}`, (request) =>
        request.fulfill({ path: `dist/${asset}` }));
    }
  }
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto(route, { waitUntil: "networkidle" });
  await page.evaluate(async () => {
    const images = [...document.images];
    for (const image of images) {
      image.loading = "eager";
      image.scrollIntoView();
    }
    await Promise.all(
      images.map(
        (image) =>
          new Promise<void>((resolve) => {
            if (image.complete && image.naturalWidth > 0) {
              resolve();
              return;
            }
            const done = () => resolve();
            image.addEventListener("load", done, { once: true });
            image.addEventListener("error", done, { once: true });
            setTimeout(done, 8000);
          }),
      ),
    );
    document.documentElement.style.overflowY = "scroll";
    // Overlay scrollbars (where the baselines were captured) take no gutter.
    // A classic scrollbar narrows the page and makes a 100vw breakout report
    // about 16px of overflow. Hide the gutter so both environments measure
    // the same content box.
    document.documentElement.style.scrollbarWidth = "none";
    window.scrollTo(0, 0);
  });
}

test.describe("layout", () => {
  for (const route of routes) {
    const routeWidths = route === "/" ? homepageWidths : widths;
    for (const width of routeWidths) {
      test(`no unexpected overflow ${route} @ ${width}`, async ({ page }) => {
        await page.setViewportSize({ width, height: 900 });
        await prepare(page, route);
        const overflow = await page.evaluate(() => {
          const doc = document.documentElement;
          const gutter = Math.max(0, window.innerWidth - doc.clientWidth);
          return doc.scrollWidth - doc.clientWidth - gutter;
        });
        const allowed = knownOverflow.has(`${route}|${width}`);
        if (!allowed) {
          expect(overflow, `${route} overflows by ${overflow}px at ${width}px`).toBeLessThanOrEqual(1);
        }
      });
    }
  }

  for (const route of articles.map((article) => `/${article.slug}/`)) {
    test(`site bar is visible ${route}`, async ({ page }) => {
      await page.setViewportSize({ width: 390, height: 844 });
      await prepare(page, route);
      const bar = page.locator("#cr-sitebar");
      await expect(bar).toBeVisible();
      const box = await bar.boundingBox();
      expect(box).not.toBeNull();
      expect(box!.y).toBeGreaterThanOrEqual(0);
      expect(box!.x).toBeGreaterThanOrEqual(-1);
      expect(box!.x + box!.width).toBeLessThanOrEqual(392);
      const background = await bar.evaluate((element) => getComputedStyle(element).backgroundColor);
      expect(background).toBe("rgb(33, 24, 50)");
    });
  }
});

test("every catalog article appears on the homepage", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  await prepare(page, "/");
  await expect(page.locator(".entry:visible")).toHaveCount(20);
  const more = page.locator("[data-show-more]");
  while (await more.isVisible()) await more.click();
  for (const article of articles) {
    const link = page.locator(`a[href="${article.slug}/"]`).first();
    await expect(link, `homepage is missing ${article.slug}`).toBeVisible();
  }
});

test.describe("research archive search", () => {
  test("filtered featured result spans the desktop archive", async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await prepare(page, "/");
    await page.getByRole("searchbox").fill("DEEP");
    const result = page.locator("[data-featured-search]");
    await expect(result).toBeVisible();
    await expect(result).toHaveCSS("grid-column", "1 / -1");
    const grid = await page.locator(".archive-grid").boundingBox();
    const box = await result.boundingBox();
    expect(box).not.toBeNull();
    expect(Math.abs(box!.width - grid!.width)).toBeLessThanOrEqual(1);
    expect(Math.abs(box!.x - grid!.x)).toBeLessThanOrEqual(1);
  });

  test("combines ticker, topic, and research type filters and clears them", async ({ page }) => {
    await page.setViewportSize({ width: 1024, height: 900 });
    await prepare(page, "/");
    await page.getByRole("searchbox", { name: "Search by topic, asset ticker, or title" }).fill("BTC");
    await page.getByLabel("Filter by topic").selectOption("bitcoin");
    await page.getByLabel("Filter by research type").selectOption("market-snapshot");
    const expected = articles.filter((article) => article.topic === "bitcoin"
      && article.assets.includes("BTC")
      && article.research_type === "market-snapshot").length;
    const plural = expected === 1 ? "investigation" : "investigations";
    await expect(page.locator(".entry:visible")).toHaveCount(expected);
    await expect(page.locator("[data-search-status]")).toContainText(`${expected} ${plural} found`);
    await page.getByRole("button", { name: "Clear" }).click();
    await expect(page.locator(".entry:visible")).toHaveCount(20);
    await expect(page.locator("[data-search-status]")).toContainText(`${articles.length} investigations`);
  });

  test("normalizes punctuation and announces empty results", async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    await prepare(page, "/");
    await page.getByRole("searchbox", { name: "Search by topic, asset ticker, or title" }).fill("deepbook’s supply question");
    await expect(page.locator("[data-featured-search]")).toBeVisible();
    await expect(page.locator(".entry:visible")).toHaveCount(1);
    await expect(page.locator("[data-search-status]")).toContainText("1 investigation found");
    await page.getByRole("searchbox", { name: "Search by topic, asset ticker, or title" }).fill("unmatched query xyz");
    await expect(page.locator(".entry:visible")).toHaveCount(0);
    await expect(page.locator("[data-empty-state]")).toBeVisible();
  });

  test("matches multiple words across asset and topic fields", async ({ page }) => {
    await page.setViewportSize({ width: 768, height: 900 });
    await prepare(page, "/");
    await page.getByRole("searchbox", { name: "Search by topic, asset ticker, or title" }).fill("AERO tokenomics");
    await expect(page.locator('.entry[data-slug="aero-at-0-68"]')).toBeVisible();
    await expect(page.locator(".entry:visible")).toHaveCount(1);
  });

  test("all article links remain in server-rendered HTML without the search script", async ({ page }) => {
    await page.route("**/search.js", (route) => route.abort());
    await page.setViewportSize({ width: 768, height: 900 });
    await prepare(page, "/");
    for (const article of articles) {
      await expect(page.locator(`a[href="${article.slug}/"]`).first()).toBeVisible();
    }
  });
});

test.describe("keyboard", () => {
  test("homepage skip link receives focus", async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await prepare(page, "/");
    await page.keyboard.press("Tab");
    const focused = await page.evaluate(() => {
      const element = document.activeElement as HTMLElement | null;
      if (!element) return null;
      const style = getComputedStyle(element);
      const rect = element.getBoundingClientRect();
      return {
        text: element.textContent?.trim() ?? "",
        outlineStyle: style.outlineStyle,
        outlineWidth: style.outlineWidth,
        top: rect.top,
      };
    });
    expect(focused?.text).toContain("Skip");
    expect(focused!.top).toBeGreaterThanOrEqual(0);
    expect(focused!.outlineStyle === "none" && focused!.outlineWidth === "0px").toBe(false);
  });

  test("article site bar link receives focus", async ({ page }) => {
    await page.setViewportSize({ width: 1440, height: 900 });
    await prepare(page, "/venice-ai-privacy/");
    await page.keyboard.press("Tab");
    const focused = await page.evaluate(() => {
      const element = document.activeElement as HTMLElement | null;
      if (!element) return null;
      const style = getComputedStyle(element);
      return {
        inBar: Boolean(element.closest("#cr-sitebar")),
        outlineStyle: style.outlineStyle,
        outlineWidth: style.outlineWidth,
      };
    });
    expect(focused?.inBar).toBe(true);
    expect(focused!.outlineStyle === "none" && focused!.outlineWidth === "0px").toBe(false);
  });
});

test.describe("accessibility", () => {
  for (const route of routes) {
    test(`no new serious issues ${route}`, async ({ page }) => {
      await page.setViewportSize({ width: 1440, height: 900 });
      await prepare(page, route);
      const results = await new AxeBuilder({ page })
        .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"])
        .analyze();
      const serious = results.violations.filter(
        (violation) => violation.impact === "critical" || violation.impact === "serious",
      );
      const unexpected = [];
      for (const violation of serious) {
        for (const node of violation.nodes) {
          const target = node.target.join(" ");
          const key = `${route}|${violation.id}|${target}`;
          if (!knownAxe.has(key)) {
            unexpected.push({ route, id: violation.id, impact: violation.impact, target, help: violation.help });
          }
        }
      }
      expect(unexpected, JSON.stringify(unexpected, null, 2)).toEqual([]);
    });
  }
});

test.describe("related notes", () => {
  test("server-rendered region and links are valid for every article", async ({ page }) => {
    for (const article of articles) {
      const route = `/${article.slug}/`;
      await prepare(page, route);
      const nav = page.locator("#cr-related");
      await expect(nav).toHaveCount(1);
      await expect(page.locator("body > :last-child")).toHaveAttribute("id", "cr-related");

      const articleLinks = nav.locator("li a");
      const hrefs = await articleLinks.evaluateAll((links) =>
        links.map((link) => (link as HTMLAnchorElement).getAttribute("href") ?? ""));
      expect(hrefs.length).toBeGreaterThanOrEqual(1);
      expect(hrefs.length).toBeLessThanOrEqual(3);
      for (const href of hrefs) {
        const target = new URL(href, `http://localhost${route}`);
        const segments = target.pathname.split("/").filter(Boolean);
        expect(segments[0]).not.toBe(article.slug);
        expect(existsSync(resolve("dist", ...segments, "index.html"))).toBe(true);
      }

      await expect(nav.getByRole("link", { name: "All notes" })).toHaveAttribute("href", "../");
      expect(existsSync(resolve("dist", "index.html"))).toBe(true);
    }
  });

  test("remains available without JavaScript", async ({ browser }) => {
    const context = await browser.newContext({ javaScriptEnabled: false });
    try {
      const page = await context.newPage();
      for (const article of articles) {
        await page.goto(`http://127.0.0.1:4173/${article.slug}/`, { waitUntil: "networkidle" });
        const nav = page.locator("#cr-related");
        await expect(nav).toBeVisible();
        const relatedLinks = await nav.locator("li a").count();
        expect(relatedLinks).toBeGreaterThanOrEqual(1);
        expect(relatedLinks).toBeLessThanOrEqual(3);
        const footerLinks = nav.locator(".cr-footer-links a");
        await expect(footerLinks).toHaveText(["Home", "Archive", "Start here", "Methodology", "About", "Glossary", "RSS", "Author", "Corrections", "Conflicts policy"]);
        await expect(nav.locator("a")).toHaveCount(relatedLinks + 1 + await footerLinks.count()
          + await nav.locator(".cr-footer-notes a").count());
        for (const link of await nav.locator("a").all()) await expect(link).toBeVisible();
        await expect(nav.getByRole("link", { name: "All notes" })).toHaveAttribute("href", "../");
      }
    } finally {
      await context.close();
    }
  });

  test("keeps computed styles consistent across articles", async ({ page }) => {
    let baseline: string[] | undefined;
    for (const article of articles) {
      await prepare(page, `/${article.slug}/`);
      const values = await page.locator("#cr-related").evaluate((element) => {
        const style = getComputedStyle(element);
        return [style.fontFamily, style.fontSize, style.color, style.backgroundColor];
      });
      if (baseline) expect(values).toEqual(baseline);
      else baseline = values;
    }
  });

  test("adds no axe violations", async ({ page }) => {
    test.slow(); // one axe scan per article outgrows the default 120 s budget
    for (const article of articles) {
      await prepare(page, `/${article.slug}/`);
      const results = await new AxeBuilder({ page }).include("#cr-related").analyze();
      expect(results.violations, JSON.stringify(results.violations, null, 2)).toEqual([]);
    }
  });
});

test.describe("visual baseline", () => {
  // Render a fixed edition through the real generator so future publications
  // do not require repainting legacy design snapshots. Functional tests above
  // still exercise the complete, current catalog.
  const snapshotHome = execFileSync("python3", ["-c", `
import build
slugs = ${JSON.stringify([...homepageBaselineSlugs])}
site = build.load_site()
notes = [note for note in build.load_notes() if note["slug"] in slugs or note["slug"] == site["featured_slug"]]
print(build.render_home(notes, site))
`], { encoding: "utf8" });
  for (const [name, route] of visualTargets) {
    for (const width of snapshotWidths) {
      test(`${name} @ ${width}`, async ({ page }) => {
        if (name === "home") {
          await page.route("http://127.0.0.1:4173/", (request) =>
            request.fulfill({ body: snapshotHome, contentType: "text/html" }));
        }
        await page.setViewportSize({ width, height: 900 });
        await prepare(page, route);
        await expect(page).toHaveScreenshot(`${name}-${width}.png`, {
          fullPage: true,
          timeout: 30_000,
        });
      });
    }
  }
});

test("shared tokens load without changing paint", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  for (const route of ["/", "/venice-ai-privacy/"]) {
    await prepare(page, route);
    const tokens = await page.evaluate(() => {
      const style = getComputedStyle(document.documentElement);
      return {
        bg: style.getPropertyValue("--cr-bg").trim(),
        ink: style.getPropertyValue("--cr-ink").trim(),
        accent: style.getPropertyValue("--cr-accent").trim(),
      };
    });
    expect(tokens, route).toEqual({ bg: "#f6f4fa", ink: "#211b30", accent: "#6c36c9" });
  }
});

test("representative images decode", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  for (const route of ["/aero-at-0-68/", "/pyth-revenue-unlock/", "/bitcoin-buying-imbalance/"]) {
    await prepare(page, route);
    const broken = await page.evaluate(() =>
      [...document.images]
        .filter((image) => !image.complete || image.naturalWidth === 0)
        .map((image) => image.alt.slice(0, 80)),
    );
    expect(broken, route).toEqual([]);
  }
});

for (const route of ["/", "/404.html"]) {
  test(`shared skip link reaches main ${route}`, async ({ page }) => {
    await prepare(page, route);
    await page.keyboard.press("Tab");
    await expect(page.locator(".skip")).toBeFocused();
    await page.keyboard.press("Enter");
    await expect(page).toHaveURL(/#main-content$/);
    await expect(page.locator("main#main-content")).toHaveCount(1);
    expect(await page.evaluate(() => document.activeElement?.id)).toBe("main-content");
  });
}


test.describe("editorial hierarchy", () => {
  test("latest edition is chronological and independent of the pinned feature", async ({ page }) => {
    await prepare(page, "/");
    await expect(page.locator("[data-latest-slug]")).toHaveCount(3);
    expect(await page.locator("[data-latest-slug]").evaluateAll((items) =>
      items.map((item) => (item as HTMLElement).dataset.latestSlug))).toEqual(articles.slice(0, 3).map((article) => article.slug));
    await page.getByRole("searchbox").fill("DEEP");
    await expect(page.locator("#latest")).toBeHidden();
    await page.getByRole("link", { name: "Latest", exact: true }).click();
    await expect(page.locator("#latest")).toBeVisible();
    await expect(page.getByRole("searchbox")).toHaveValue("");
  });

  test("URL filters restore matching results and clear without losing unrelated parameters", async ({ page }) => {
    await prepare(page, "/?q=AERO&topic=tokenomics&ref=reader#notes");
    await expect(page.getByRole("searchbox")).toHaveValue("AERO");
    await expect(page.getByLabel("Filter by topic")).toHaveValue("tokenomics");
    await expect(page.locator('.entry[data-slug="aero-at-0-68"]')).toBeVisible();
    await page.getByRole("button", { name: "Clear", exact: true }).click();
    await expect(page.locator(".entry:visible")).toHaveCount(20);
    await expect(page).toHaveURL(/\?ref=reader#notes$/);
    await expect(page.locator("#latest")).toBeVisible();
  });

  test("section guide works by keyboard, uses actual headings, and fits mobile", async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 900 });
    for (const article of articles) {
      await prepare(page, `/${article.slug}/`);
      const meta = page.locator("#cr-sitebar .cr-note-meta");
      await meta.locator(":scope > summary").click();
      const summary = meta.locator(".cr-outline > summary");
      await summary.focus();
      await page.keyboard.press("Enter");
      await expect(meta.locator(".cr-outline")).toHaveAttribute("open", "");
      const links = meta.locator("ol a");
      expect(await links.count()).toBeGreaterThan(0);
      for (const link of await links.all()) {
        const target = (await link.getAttribute("href"))!.slice(1);
        expect(await page.evaluate((id) => document.getElementById(id)?.tagName, target)).toBe("H2");
      }
      expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth), article.slug).toBeLessThanOrEqual(1);
      const href = await links.last().getAttribute("href");
      await links.last().click();
      expect(new URL(page.url()).hash).toBe(href);
    }
  });

  for (const width of widths) {
    test(`archive controls have comfortable touch targets @ ${width}`, async ({ page }) => {
      await page.setViewportSize({ width, height: 900 });
      await prepare(page, "/");
      for (const control of await page.locator(".filters input, .filters select, .filters button").all()) {
        const box = await control.boundingBox();
        expect(box!.height).toBeGreaterThanOrEqual(44);
        expect(box!.width).toBeGreaterThanOrEqual(44);
      }
    });
  }
});
