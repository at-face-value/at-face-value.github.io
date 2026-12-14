(() => {
  const search = document.getElementById("record-search");
  const outcome = document.getElementById("record-outcome");
  const status = document.getElementById("filter-status");
  const clear = document.getElementById("clear-filters");
  const filters = document.getElementById("record-filters");
  const empty = document.getElementById("no-results");
  if (!search || !outcome || !status || !clear || !filters || !empty) return;
  const normalize = value => value.normalize("NFKD").replace(/\p{M}/gu, "").toLocaleLowerCase();
  const records = [...document.querySelectorAll("article.record")].map(node => ({
    node, text: normalize(node.dataset.search || node.textContent)
  }));
  function filterRecords() {
    const terms = normalize(search.value).trim().split(/\s+/).filter(Boolean);
    let visible = 0;
    for (const {node, text} of records) {
      const match = (!outcome.value || node.dataset.outcome === outcome.value) && terms.every(term => text.includes(term));
      node.hidden = !match;
      if (match) visible++;
    }
    status.textContent = visible + " of " + records.length + " records shown";
    empty.hidden = visible !== 0;
  }
  search.addEventListener("input", filterRecords);
  outcome.addEventListener("change", filterRecords);
  clear.addEventListener("click", () => {
    search.value = "";
    outcome.value = "";
    filterRecords();
    search.focus();
  });
  filters.hidden = false;
  filterRecords();
})();
