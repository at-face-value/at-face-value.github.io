(() => {
  const search = document.getElementById("record-search");
  const outcome = document.getElementById("record-outcome");
  const status = document.getElementById("filter-status");
  const clear = document.getElementById("clear-filters");
  const filters = document.getElementById("record-filters");
  const empty = document.getElementById("no-results");
  if (!search || !outcome || !status || !clear || !filters || !empty) return;
  const normalize = value => value.normalize("NFKD").replace(/\p{M}/gu, "").toLocaleLowerCase();
  // Treat common DOI prefixes as shorthand, including when combined with other terms.
  const searchTerms = value => normalize(value)
    .replace(/(^|\s)(?:doi:\s*)?(?:https?:\/\/)?(?:dx\.)?doi\.org\/(?=10\.\d{4,9}\/)/g, "$1")
    .replace(/(^|\s)doi:\s*(?=10\.\d{4,9}\/)/g, "$1")
    .trim().split(/\s+/).filter(Boolean);
  const records = [...document.querySelectorAll("article.record")].map(node => ({
    node, text: normalize(node.dataset.search || node.textContent)
  }));
  function filterRecords() {
    const terms = searchTerms(search.value);
    let visible = 0;
    for (const {node, text} of records) {
      const match = (!outcome.value || node.dataset.outcome === outcome.value) && terms.every(term => text.includes(term));
      node.hidden = !match;
      if (match) visible++;
    }
    status.textContent = visible + " of " + records.length + " records shown";
    empty.hidden = visible !== 0;
  }
  function restoreFilters() {
    const params = new URLSearchParams(location.search);
    search.value = params.get("q") || "";
    outcome.value = params.get("outcome") || "";
    if (outcome.selectedIndex === -1) outcome.value = "";
    filterRecords();
  }
  function updateFilters() {
    filterRecords();
    // Static file browsing still works where a browser restricts History API writes.
    const url = new URL(location.href);
    for (const [name, value] of [["q", search.value.trim()], ["outcome", outcome.value]]) {
      if (value) url.searchParams.set(name, value);
      else url.searchParams.delete(name);
    }
    if (url.href !== location.href) {
      try { history.replaceState(history.state, "", url); }
      catch (error) { if (error.name !== "SecurityError") throw error; }
    }
  }
  search.addEventListener("input", updateFilters);
  outcome.addEventListener("change", updateFilters);
  clear.addEventListener("click", () => {
    search.value = "";
    outcome.value = "";
    updateFilters();
    search.focus();
  });
  filters.hidden = false;
  window.addEventListener("popstate", restoreFilters);
  restoreFilters();
})();
