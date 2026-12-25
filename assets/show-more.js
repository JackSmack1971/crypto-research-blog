(() => {
  const STEP = 20;
  const grid = document.querySelector(".archive-grid");
  const button = document.querySelector("[data-show-more]");
  if (!(grid instanceof HTMLElement) || !(button instanceof HTMLButtonElement)) return;

  const entries = [...grid.querySelectorAll(".entry")];
  let shown = STEP;

  function update() {
    entries.forEach((entry, index) => { entry.hidden = index >= shown; });
    if (shown >= entries.length) {
      button.remove();
      return;
    }
    button.hidden = false;
    button.textContent = `Show more (${shown} of ${entries.length})`;
  }

  button.addEventListener("click", () => {
    shown += STEP;
    update();
  });
  update();
})();
