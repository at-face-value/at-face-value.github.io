(() => {
  const search = document.getElementById("record-search");
  const causal = document.getElementById("record-causal");
  const outcome = document.getElementById("record-outcome");
  const status = document.getElementById("filter-status");
  const clear = document.getElementById("clear-filters");
  const filters = document.getElementById("record-filters");
  const empty = document.getElementById("no-results");
  const topicMode = document.getElementById("include-topic-matches");
  if (!search || !status || !clear || !filters || !empty) return;
  const facets = [...filters.querySelectorAll("fieldset[data-facet]")].map(field => ({
    name: field.dataset.facet,
    inputs: [...field.querySelectorAll("input")],
    count: field.closest("details").querySelector(".facet-count"),
  }));
  const topicTerms = JSON.parse(filters.dataset.topicTerms || "[]");
  const noun = filters.dataset.resultNoun || "records";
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
    const wholeQuery = terms.join(" ");
    const topics = topicMode?.checked ? topicTerms.filter(term => [term.label, ...(term.synonyms || [])]
      .some(alias => searchTerms(alias).join(" ") === wholeQuery)).map(term => term.id) : [];
    const selected = facets.map(({name, inputs, count}) => {
      const values = inputs.filter(input => input.checked).map(input => input.value);
      count.textContent = values.length ? ` (${values.length} selected)` : "";
      return {name, values};
    });
    let visible = 0;
    let added = 0;
    for (const {node, text} of records) {
      const literal = terms.every(term => text.includes(term));
      const topicAlias = topics.some(topic => (node.dataset.topic || "").split(" ").includes(topic));
      const match = (literal || topicAlias) && (!outcome?.value || node.dataset.outcome === outcome.value)
        && (!causal?.checked || node.dataset.causal === "1")
        && selected.every(({name, values}) => !values.length
          || values.some(value => (node.dataset[name] || "").split(" ").includes(value)));
      node.hidden = !match;
      if (match) {
        visible++;
        if (!literal && topicAlias) added++;
      }
    }
    status.textContent = visible + " of " + records.length + " " + noun + " shown"
      + (added ? ` (${added} added by topic match)` : "");
    empty.hidden = visible !== 0;
  }
  function restoreFilters() {
    const params = new URLSearchParams(location.search);
    search.value = params.get("q") || "";
    if (outcome) {
      outcome.value = params.get("outcome") || "";
      if (outcome.selectedIndex === -1) outcome.value = "";
    }
    if (causal) causal.checked = params.get("causal") === "1";
    if (topicMode) topicMode.checked = params.get("literal") !== "1";
    for (const {name, inputs} of facets) {
      const values = params.getAll(name);
      for (const input of inputs) input.checked = values.includes(input.value);
    }
    filterRecords();
  }
  function updateFilters() {
    filterRecords();
    // Static file browsing still works where a browser restricts History API writes.
    const url = new URL(location.href);
    const state = [["q", [search.value.trim()]]];
    if (causal) state.push(["causal", [causal.checked ? "1" : ""]]);
    if (outcome) state.push(["outcome", [outcome.value]]);
    if (topicMode) state.push(["literal", [topicMode.checked ? "" : "1"]]);
    for (const {name, inputs} of facets) {
      state.push([name, inputs.filter(input => input.checked).map(input => input.value)]);
    }
    for (const [name, values] of state) {
      url.searchParams.delete(name);
      for (const value of values.filter(Boolean)) url.searchParams.append(name, value);
    }
    if (url.href !== location.href) {
      try { history.replaceState(history.state, "", url); }
      catch (error) { if (error.name !== "SecurityError") throw error; }
    }
  }
  search.addEventListener("input", updateFilters);
  causal?.addEventListener("change", updateFilters);
  outcome?.addEventListener("change", updateFilters);
  topicMode?.addEventListener("change", updateFilters);
  for (const {inputs} of facets) {
    for (const input of inputs) input.addEventListener("change", updateFilters);
  }
  clear.addEventListener("click", () => {
    search.value = "";
    if (causal) causal.checked = false;
    if (outcome) outcome.value = "";
    if (topicMode) topicMode.checked = true;
    for (const {inputs} of facets) {
      for (const input of inputs) input.checked = false;
    }
    updateFilters();
    search.focus();
  });
  filters.hidden = false;
  window.addEventListener("popstate", restoreFilters);
  restoreFilters();
})();
