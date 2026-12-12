const search = document.getElementById("record-search");
const outcome = document.getElementById("record-outcome");
const status = document.getElementById("filter-status");
const records = [...document.querySelectorAll("article.record")];

function filterRecords() {
  const query = search.value.trim().toLocaleLowerCase();
  const selected = outcome.value;
  let visible = 0;
  for (const record of records) {
    const match = (!selected || record.dataset.outcome === selected) &&
      (!query || record.textContent.toLocaleLowerCase().includes(query));
    record.hidden = !match;
    if (match) visible++;
  }
  status.textContent = `${visible} of ${records.length} records shown`;
}

search.addEventListener("input", filterRecords);
outcome.addEventListener("change", filterRecords);
filterRecords();
