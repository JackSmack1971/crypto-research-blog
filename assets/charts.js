// 13px label floor for chart SVGs on phones, and swipe cues only where content scrolls.
// Changes wrappers and inline CSS only; SVG markup is left as written.
(() => {
  "use strict";
  const FLOOR = 13;
  const phone = window.matchMedia("screen and (max-width: 600px)");
  const WRAPPERS = ".table-wrap, .table-scroll, .tablewrap, .scroll, .cr-table, .data-table-scroll, " +
    ".data-scroll, .imn-table-scroll, .imn-table-wrap, .stage-table, .chart-scroll, .cr-chart-scroll, .cr-table-scroll";
  const originals = new Map(); // element -> the inline style it had before we changed it

  const charts = () => [...document.querySelectorAll("body.cr-article svg")].filter(
    (svg) => !svg.closest("#cr-sitebar, #cr-related") && !svg.parentElement.closest("svg") && svg.querySelector("text"));

  const scrolls = (element) => /auto|scroll/.test(getComputedStyle(element).overflowX);

  function wrapperFor(svg) {
    for (let node = svg.parentElement; node && node !== document.body; node = node.parentElement) {
      if (node.matches(WRAPPERS) || scrolls(node)) return node;
    }
    const wrapper = document.createElement("div");
    wrapper.className = "cr-chart-scroll";
    wrapper.setAttribute("data-cr-presentation", "");
    svg.before(wrapper);
    wrapper.append(svg);
    return wrapper;
  }

  // Smallest on-screen size of any visible label, or Infinity.
  function smallestLabel(svg) {
    let smallest = Infinity;
    for (const text of svg.querySelectorAll("text, tspan, textPath")) {
      if (![...text.childNodes].some((child) => child.nodeType === 3 && child.data.trim())) continue;
      const style = getComputedStyle(text);
      const matrix = text.getScreenCTM();
      if (!matrix || style.visibility === "hidden" || !text.getClientRects().length) continue;
      smallest = Math.min(smallest, parseFloat(style.fontSize) * Math.hypot(matrix.c, matrix.d));
    }
    return smallest;
  }

  function restore() {
    for (const [element, style] of originals) {
      if (style === null) element.removeAttribute("style");
      else element.setAttribute("style", style);
    }
    originals.clear();
  }

  function remember(element) {
    if (!originals.has(element)) originals.set(element, element.getAttribute("style"));
  }

  function enlarge(svg) {
    const width = svg.getBoundingClientRect().width;
    const smallest = smallestLabel(svg);
    if (!width || smallest >= FLOOR) return;
    const wrapper = wrapperFor(svg);
    remember(wrapper);
    if (!scrolls(wrapper)) wrapper.style.overflowX = "auto";
    // Keep the wider chart from stretching grid or flex ancestors and the page.
    wrapper.style.maxWidth = "100%";
    wrapper.style.minWidth = "0";
    wrapper.style.contain = "inline-size";
    remember(svg);
    // Equals ceil(viewBoxWidth * 13 / minFontSize), and also covers scaled <g> groups.
    svg.style.setProperty("min-width", `${Math.ceil((width * FLOOR) / smallest)}px`, "important");
  }

  function labelFor(wrapper) {
    const title = wrapper.closest("figure")?.querySelector(".cr-figure__title, caption, figcaption");
    return title?.textContent.replace(/\s+/g, " ").trim() || "Data table";
  }

  function updateCue(wrapper) {
    let cue = wrapper.previousElementSibling;
    if (!cue?.classList.contains("cr-swipe-cue")) cue = null;
    const overflows = phone.matches && wrapper.clientWidth > 0 && wrapper.scrollWidth > wrapper.clientWidth + 1;
    if (overflows) {
      if (!cue) {
        cue = document.createElement("p");
        cue.className = "cr-swipe-cue";
        cue.setAttribute("data-cr-presentation", "");
        cue.setAttribute("aria-hidden", "true");
        cue.textContent = "Swipe for more →";
        wrapper.before(cue);
      }
      for (const [name, value] of [["tabindex", "0"], ["role", "region"], ["aria-label", labelFor(wrapper)]]) {
        if (!wrapper.hasAttribute(name)) wrapper.setAttribute(name, value);
      }
    }
    if (cue) cue.style.display = overflows ? "" : "none";
    wrapper.toggleAttribute("data-cr-fits", !overflows);
  }

  // Tables of 1-3 columns must fit a phone; unbroken strings need breaking anywhere.
  function fitNarrowTables() {
    for (const element of document.querySelectorAll('[data-cols="1"], [data-cols="2"], [data-cols="3"]')) {
      element.removeAttribute("data-cr-tight");
      if (!phone.matches) continue;
      const box = element.tagName === "TABLE" ? element.parentElement : element;
      const width = element.tagName === "TABLE" ? element.offsetWidth : element.scrollWidth;
      if (box.clientWidth > 0 && width > box.clientWidth + 1) element.setAttribute("data-cr-tight", "");
    }
  }

  function apply() {
    restore();
    fitNarrowTables();
    const wrappers = new Set(document.querySelectorAll(WRAPPERS));
    if (phone.matches) {
      charts().forEach(enlarge);
      charts().forEach((svg) => {
        for (let node = svg.parentElement; node && node !== document.body; node = node.parentElement) {
          if (node.matches(WRAPPERS) || scrolls(node)) return void wrappers.add(node);
        }
      });
    }
    wrappers.forEach(updateCue);
  }

  let frame = 0;
  const schedule = () => {
    cancelAnimationFrame(frame);
    frame = requestAnimationFrame(apply);
  };

  // Drop the edge fade once the reader reaches the last column. Scroll does not bubble.
  document.addEventListener("scroll", ({ target }) => {
    if (target instanceof Element && target.matches(WRAPPERS)) {
      target.toggleAttribute("data-cr-end", target.scrollLeft + target.clientWidth >= target.scrollWidth - 1);
    }
  }, true);

  apply();
  // Phone browsers resize on scroll as the address bar moves; only a new width matters,
  // and re-measuring would reset the reader's horizontal scroll position.
  let lastWidth = window.innerWidth;
  window.addEventListener("resize", () => {
    if (window.innerWidth === lastWidth) return;
    lastWidth = window.innerWidth;
    schedule();
  });
  window.addEventListener("beforeprint", restore);
  window.addEventListener("afterprint", schedule);
  window.addEventListener("load", schedule);
  // Charts inside a closed <details> have no size until it opens.
  document.addEventListener("toggle", schedule, true);
  document.fonts?.ready.then(schedule);
})();
