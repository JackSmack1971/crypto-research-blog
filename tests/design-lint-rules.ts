// Browser rules of the design lint, shared by design-lint.spec.ts and design-lint-negative.spec.ts.
import type { Page } from "@playwright/test";

/** IMN-003: every article prose link is accent-coloured and underlined. */
export function linkFindings(page: Page): Promise<string[]> {
  return page.evaluate(() =>
    [...document.querySelectorAll<HTMLAnchorElement>("body.cr-article a[href]")]
      .filter((a) => !a.closest("#cr-sitebar, #cr-related, svg") && !a.matches(".cr-btn, .primary-link")
        && a.checkVisibility() && !/^Skip\b/.test(a.textContent!.trim()))
      .flatMap((a) => {
        const style = getComputedStyle(a);
        return style.color === "rgb(108, 54, 201)" && style.textDecorationLine.includes("underline")
          ? []
          : [`IMN-003 link "${a.textContent?.trim().slice(0, 40)}" is ${style.color}, ${style.textDecorationLine}`];
      }));
}

/** IMN-004: locked H2, H1 weight and 18px body prose. */
export function typeFindings(page: Page, h2Size: string): Promise<string[]> {
  return page.evaluate((h2Size) => {
    const essay = (selector: string) => [...document.querySelectorAll(`body.cr-article ${selector}`)]
      .filter((el) => !el.closest("#cr-sitebar, #cr-related, svg") && el.checkVisibility());
    const found: string[] = [];
    const describe = (el: Element) => `"${el.textContent?.trim().slice(0, 40)}"`;
    for (const h2 of essay("h2")) {
      const { fontSize, fontWeight } = getComputedStyle(h2);
      if (fontSize !== h2Size || fontWeight !== "500") {
        found.push(`IMN-004 h2 ${describe(h2)} is ${fontSize}/${fontWeight}, want ${h2Size}/500`);
      }
    }
    for (const h1 of essay("h1")) {
      const { fontWeight } = getComputedStyle(h1);
      if (fontWeight !== "500") found.push(`IMN-004 h1 ${describe(h1)} weight is ${fontWeight}`);
    }
    // Body prose: unclassed paragraphs and list items of the essay, not figures,
    // tables, headers, asides, footers or source lists, which have their own sizes.
    const apart = "header, footer, nav, aside, figure, table, blockquote, details, "
      + ".sources, .references, .source-list, .callout, .cr-callout, .cr-takeaways, "
      // Spec 3.2 sizes pull quotes separately from body prose.
      + ".pull, .quote";
    for (const p of essay(":is(main, article) :is(p, li):not([class])")) {
      if (p.closest(apart)) continue;
      const { fontSize } = getComputedStyle(p);
      if (fontSize !== "18px") found.push(`IMN-004 prose ${describe(p)} is ${fontSize}`);
    }
    return found;
  }, h2Size);
}

/** IMN-005: light reading template. */
export function templateFindings(page: Page): Promise<string[]> {
  return page.evaluate(() => {
    const found: string[] = [];
    if (document.body.classList.contains("cr-dark")) found.push("IMN-005 body has .cr-dark");
    const background = getComputedStyle(document.body).backgroundColor;
    if (background !== "rgb(246, 244, 250)") found.push(`IMN-005 body background is ${background}`);
    return found;
  });
}

/**
 * IMN-006: chart width and 13px label floor.
 * Approved deviation (Phase 3.3, PR #108): a non-bar chart may stay wide and scroll
 * inside a wrapper that shows .cr-swipe-cue.
 */
export function chartFindings(page: Page): Promise<string[]> {
  return page.evaluate(() => {
    const found: string[] = [];
    const chrome = "#cr-sitebar, #cr-related, #cr-footer";
    const containers = ".chart-scroll, .cr-chart-scroll, .cr-chart-bars, .chart-wrap, .chart, "
      + ".svg-wrap, .line-scroll, .graphic-scroll, .diagram";
    // A chart is an SVG with text labels or a viewBox wide enough to be more than an icon.
    const charts = [...document.querySelectorAll<SVGSVGElement>("svg")].filter((svg) =>
      !svg.closest(chrome) && !svg.parentElement!.closest("svg")
      && (svg.querySelector("text") || (svg.viewBox.baseVal?.width ?? 0) > 100));
    const isBar = (svg: Element) => [svg, svg.parentElement!]
      .some((el) => el.nextElementSibling?.matches(".cr-chart-bars"));
    const cued = (element: Element) => {
      for (let node: Element | null = element; node && node !== document.body; node = node.parentElement) {
        const cue = node.previousElementSibling;
        if (cue?.matches(".cr-swipe-cue") && cue.checkVisibility()) return true;
      }
      return false;
    };
    const exempt = (element: Element) => {
      const inside = element instanceof SVGSVGElement ? [element] : [...element.querySelectorAll("svg")];
      return inside.length > 0 && !inside.some(isBar) && cued(element);
    };
    const name = (el: Element) => `${el.tagName.toLowerCase()}.${el.getAttribute("class") ?? ""} `
      + `"${(el.getAttribute("aria-label") ?? el.textContent ?? "").trim().replace(/\s+/g, " ").slice(0, 40)}"`;

    const boxes = [...document.querySelectorAll(containers)].filter((el) => !el.closest(chrome));
    for (const element of [...boxes, ...charts]) {
      if (!element.checkVisibility() || exempt(element)) continue;
      const minWidth = parseFloat(getComputedStyle(element).minWidth) || 0;
      if (minWidth > 360) found.push(`IMN-006 ${name(element)} has min-width ${minWidth}px`);
      // scrollWidth is an HTML measure; an SVG's equivalent is its rendered width.
      const width = element instanceof SVGSVGElement
        ? element.getBoundingClientRect().width : element.scrollWidth;
      if (width > 358) found.push(`IMN-006 ${name(element)} is ${Math.round(width)}px wide`);
    }

    for (const text of document.querySelectorAll<SVGTextContentElement>("svg :is(text, tspan, textPath)")) {
      if (text.closest(chrome) || !text.checkVisibility({ visibilityProperty: true })) continue;
      if (![...text.childNodes].some((child) => child.nodeType === 3 && child.textContent!.trim())) continue;
      const matrix = text.getScreenCTM();
      if (!matrix) continue;
      const size = parseFloat(getComputedStyle(text).fontSize) * Math.hypot(matrix.c, matrix.d);
      if (size < 12.99) found.push(`IMN-006 svg text "${text.textContent!.trim().slice(0, 30)}" renders at ${size.toFixed(1)}px`);
    }
    // HTML labels of CSS charts.
    for (const box of boxes) {
      for (const element of [box, ...box.querySelectorAll("*")]) {
        if (element.closest("svg") || !element.checkVisibility({ visibilityProperty: true })) continue;
        if (![...element.childNodes].some((child) => child.nodeType === 3 && child.textContent!.trim())) continue;
        const size = parseFloat(getComputedStyle(element).fontSize);
        if (size < 12.99) found.push(`IMN-006 chart text "${element.textContent!.trim().slice(0, 30)}" is ${size}px`);
      }
    }
    return [...new Set(found)];
  });
}

/** IMN-007: narrow tables fit; wide tables that overflow are cued, focusable and pinned. */
export function tableFindings(page: Page): Promise<string[]> {
  return page.evaluate(() => {
    const found: string[] = [];
    for (const table of document.querySelectorAll("table")) {
      if (!table.checkVisibility() || !table.rows.length) continue;
      const columns = [...table.rows[0].cells].reduce((sum, cell) => sum + cell.colSpan, 0);
      const wrapper = table.closest<HTMLElement>(".cr-table-scroll");
      const holder = wrapper ?? table.parentElement!;
      const width = Math.max(table.offsetWidth, table.scrollWidth);
      // A 1-3 column table has a fixed limit; a wider one overflows when it has to scroll.
      const overflows = columns <= 3
        ? width > 358 || width > holder.clientWidth + 1
        : width > holder.clientWidth + 1;
      if (!overflows) continue;
      const label = `table "${table.textContent!.trim().replace(/\s+/g, " ").slice(0, 40)}" (${columns} columns)`;
      if (columns <= 3) {
        found.push(`IMN-007 ${label} is ${width}px wide`);
        continue;
      }
      const missing: string[] = [];
      if (!wrapper) missing.push(".cr-table-scroll");
      if (holder.getAttribute("tabindex") !== "0") missing.push('tabindex="0"');
      if (!holder.getAttribute("aria-label")) missing.push("aria-label");
      const firstCells = [...table.rows].map((row) => row.cells[0]).filter((cell) => cell && cell.colSpan === 1);
      if (!firstCells.length || firstCells.some((cell) => getComputedStyle(cell).position !== "sticky")) {
        missing.push("sticky first column");
      }
      const cue = holder.previousElementSibling;
      if (!cue?.matches(".cr-swipe-cue") || !cue.checkVisibility()) missing.push("visible .cr-swipe-cue");
      if (missing.length) found.push(`IMN-007 ${label} lacks ${missing.join(", ")}`);
    }
    return found;
  });
}

/** IMN-008: unified header with the mobile mark and no second masthead. */
export function headerFindings(page: Page): Promise<string[]> {
  return page.evaluate(() => {
    const found: string[] = [];
    const bar = document.querySelector("#cr-sitebar");
    if (!bar || !bar.checkVisibility()) return ["IMN-008 #cr-sitebar is missing"];
    const mark = bar.querySelector(".cr-monogram");
    if (!mark || !mark.checkVisibility({ visibilityProperty: true }) || !mark.getBoundingClientRect().width) {
      found.push("IMN-008 .cr-monogram is not visible");
    }
    // 2.5 replaced this link with the Archive nav item, so none may remain.
    if ([...document.querySelectorAll("a")].some((a) => a.textContent!.includes("Research archive ↗"))) {
      found.push('IMN-008 "Research archive ↗" remains');
    }
    const height = bar.getBoundingClientRect().height;
    if (height > 120) found.push(`IMN-008 header is ${Math.round(height)}px tall`);
    if (document.body.classList.contains("cr-article")) {
      for (const mast of document.querySelectorAll(".mast:not(main *), .masthead, .site-head")) {
        if (mast.checkVisibility({ visibilityProperty: true })) {
          found.push(`IMN-008 local masthead .${mast.getAttribute("class")} is visible`);
        }
      }
    }
    return found;
  });
}

/**
 * IMN-009: featured images are 1.9:1 with width, height and alt.
 * The photo WARN is left to tools/imn_design_lint.py, which owns that heuristic.
 */
export function imageFindings(page: Page): Promise<string[]> {
  return page.evaluate(async () => {
    const found: string[] = [];
    for (const image of document.querySelectorAll<HTMLImageElement>('img[src*="assets/featured/"]')) {
      const file = image.getAttribute("src")!.split("/").pop();
      for (const name of ["width", "height", "alt"]) {
        if (!image.hasAttribute(name)) found.push(`IMN-009 ${file} has no ${name} attribute`);
      }
      // A separate Image measures the file even when the page's copy is lazy or hidden.
      const source = new Image();
      source.src = image.src;
      await source.decode();
      const ratio = source.naturalWidth / source.naturalHeight;
      if (ratio < 1.86 || ratio > 1.94) found.push(`IMN-009 ${file} ratio is ${ratio.toFixed(3)}`);
    }
    return [...new Set(found)];
  });
}

/** IMN-010: no horizontal overflow and 44px nav, footer, button and filter controls. */
export async function reflowFindings(page: Page, width: number): Promise<string[]> {
  const overflow = await page.evaluate(() =>
    document.documentElement.scrollWidth - document.documentElement.clientWidth);
  // Menu links have a size only while their disclosure is open.
  await page.evaluate(() => {
    for (const details of document.querySelectorAll<HTMLDetailsElement>("#cr-sitebar details")) details.open = true;
  });
  const small = await page.evaluate(() =>
    [...document.querySelectorAll("nav :is(a, button, summary), footer :is(a, button, summary), "
      + 'button, [role="button"], .filters :is(input, select)')]
      .filter((control) => control.checkVisibility({ visibilityProperty: true }))
      .flatMap((control) => {
        const box = control.getBoundingClientRect();
        if (box.width >= 43.99 && box.height >= 43.99) return [];
        const label = (control.textContent || control.getAttribute("aria-label") || control.tagName).trim();
        return [`"${label.slice(0, 30)}" is ${Math.round(box.width)}x${Math.round(box.height)}`];
      }));
  return [
    ...(overflow > 0 ? [`IMN-010 @${width} document overflows by ${overflow}px`] : []),
    ...small.map((detail) => `IMN-010 @${width} control ${detail}`),
  ];
}

/** IMN-011: how an injected hosting badge computes on this page. */
export function badgeDisplay(page: Page): Promise<string> {
  return page.evaluate(() => {
    const badge = document.body.appendChild(document.createElement("iframe"));
    badge.id = "nl-badge-frame";
    return getComputedStyle(badge).display;
  });
}
