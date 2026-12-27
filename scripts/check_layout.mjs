#!/usr/bin/env node
// Lightweight layout check over every built page, in one browser tab.
// Usage: build first, then `node scripts/check_layout.mjs [distDir]`. Exits 1 on any finding.
// Covers page overflow at five widths and the phone table rules (spec 7.2, lint IMN-007).
// It is not a substitute for tests/visual.spec.ts.
import { chromium } from "@playwright/test";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { createServer } from "node:http";
import { dirname, extname, join, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";

const dist = resolve(process.argv[2] ?? join(dirname(fileURLToPath(import.meta.url)), "..", "dist"));
const WIDTHS = [320, 390, 768, 1024, 1440];
const TYPES = {
  ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".jpg": "image/jpeg",
  ".png": "image/png", ".webp": "image/webp", ".svg": "image/svg+xml", ".woff2": "font/woff2",
};

if (!existsSync(join(dist, "index.html"))) {
  console.error(`No build in ${dist}. Run python build.py first.`);
  process.exit(2);
}

// Every directory holding an index.html, at any depth, plus the 404 page.
const routes = readdirSync(dist, { recursive: true })
  .map((file) => file.split(sep).join("/"))
  .filter((file) => file === "index.html" || file.endsWith("/index.html") || file === "404.html")
  .map((file) => file.replace(/index\.html$/, ""))
  .sort();

const server = createServer((request, response) => {
  let path = decodeURIComponent(new URL(request.url, "http://localhost").pathname);
  if (path.endsWith("/")) path += "index.html";
  const file = join(dist, path);
  try {
    if (!file.startsWith(dist + sep)) throw new Error("outside dist");
    const body = readFileSync(file);
    response.setHeader("content-type", TYPES[extname(file)] ?? "application/octet-stream");
    response.end(body);
  } catch {
    response.statusCode = 404;
    response.end();
  }
});

// Runs in the page at 390px with every <details> open.
function tableFindings() {
  const found = [];
  let narrow = 0;
  let wide = 0;
  for (const element of document.querySelectorAll("[data-cols]")) {
    if (!element.getClientRects().length) continue;
    const columns = Number(element.dataset.cols);
    const isTable = element.tagName === "TABLE";
    const table = isTable ? element : element.querySelector("table");
    const content = isTable ? element.offsetWidth : element.scrollWidth;
    const box = isTable ? element.parentElement.clientWidth : element.clientWidth;
    const clipped = element.getBoundingClientRect().right > innerWidth + 1;
    const cue = element.previousElementSibling;
    const cued = cue?.matches(".cr-swipe-cue") && getComputedStyle(cue).display !== "none";
    const name = `${columns}-column ${element.className || element.tagName.toLowerCase()}`;
    if (columns <= 3) {
      narrow += 1;
      if (content > box + 1 || clipped) found.push(`${name}: overflows (${content}px in ${box}px)`);
      if (cued) found.push(`${name}: has a swipe cue`);
      continue;
    }
    wide += 1;
    if (isTable) { found.push(`${name}: not wrapped`); continue; }
    if (clipped) found.push(`${name}: wrapper wider than the screen`);
    if (content <= box + 1) continue;
    const cell = table.querySelector("tbody :is(td, th):first-child:not([colspan])") ?? table.querySelector("td, th");
    const missing = [
      !element.classList.contains("cr-table-scroll") && ".cr-table-scroll",
      !cued && "swipe cue",
      element.getAttribute("tabindex") !== "0" && "tabindex=0",
      element.getAttribute("role") !== "region" && "role=region",
      !element.getAttribute("aria-label") && "aria-label",
      getComputedStyle(cell).position !== "sticky" && "sticky first column",
    ].filter(Boolean);
    if (missing.length) found.push(`${name}: missing ${missing.join(", ")}`);
  }
  return { found, narrow, wide };
}

await new Promise((done) => server.listen(0, "127.0.0.1", done));
const origin = `http://127.0.0.1:${server.address().port}/`;
const findings = [];
let narrow = 0;
let wide = 0;
let browser;
try {
  browser = await chromium.launch();
  const page = await browser.newPage();
  for (const route of routes) {
    for (const width of WIDTHS) {
      await page.setViewportSize({ width, height: 844 });
      // Load each width afresh so charts.js measures at that width.
      await page.goto(origin + route, { waitUntil: "load" });
      await page.evaluate(() => document.fonts.ready);
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      if (overflow > 1) findings.push(`/${route} @${width}: page overflows by ${overflow}px`);
      if (width !== 390) continue;
      await page.evaluate(() => document.querySelectorAll("details").forEach((d) => { d.open = true; }));
      // charts.js re-measures on the next frame after a <details> opens.
      await page.evaluate(() => new Promise((done) => requestAnimationFrame(() => requestAnimationFrame(done))));
      const tables = await page.evaluate(tableFindings);
      narrow += tables.narrow;
      wide += tables.wide;
      findings.push(...tables.found.map((text) => `/${route} @390: ${text}`));
    }
  }
} finally {
  await browser?.close();
  server.close();
}

console.log(`${routes.length} pages, ${WIDTHS.length} widths, ${narrow} tables of 1-3 columns, ${wide} of 4+.`);
for (const finding of findings) console.log(finding);
console.log(`${findings.length} finding(s).`);
process.exit(findings.length ? 1 : 0);
