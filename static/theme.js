/* The system preference is the default; a manual selection persists locally. */
(() => {
  const key = "afv-appearance";
  const valid = new Set(["system", "light", "dark"]);
  const stored = () => {
    try {
      const value = localStorage.getItem(key);
      return valid.has(value) ? value : "system";
    } catch (_) { return "system"; }
  };
  const apply = (value) => {
    if (value === "system") document.documentElement.removeAttribute("data-theme");
    else document.documentElement.dataset.theme = value;
  };
  apply(stored());
  document.addEventListener("DOMContentLoaded", () => {
    const control = document.getElementById("appearance-control");
    const select = document.getElementById("theme-select");
    if (!control || !select) return;
    select.value = stored();
    control.hidden = false;
    select.addEventListener("change", () => {
      if (!valid.has(select.value)) return;
      apply(select.value);
      try { localStorage.setItem(key, select.value); } catch (_) {}
    });
    window.addEventListener("storage", (event) => {
      if (event.key === key || event.key === null) {
        select.value = stored();
        apply(select.value);
      }
    });
  });
})();
