(() => {
  for (const button of document.querySelectorAll("button[data-copy]")) {
    const text = document.getElementById(button.dataset.copy);
    const status = button.parentElement.querySelector('[role="status"]');
    button.hidden = false;
    button.addEventListener("click", async () => {
      status.textContent = "";
      try {
        await navigator.clipboard.writeText(text.value);
        status.textContent = "Copied to clipboard.";
      } catch {
        text.focus();
        text.select();
        status.textContent = "Automatic copy failed. Copy the selected text manually.";
      }
    });
  }
})();
