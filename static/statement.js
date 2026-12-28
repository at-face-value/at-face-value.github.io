// The same disclosure is used for authored statements, revisions and AFV follow-ups.
(() => {
 let sequence = 0;
 function previewEnd(text) {
  if (Array.from(text.trim()).length <= 600) return 0;
  const start = text.search(/\S/);
  const body = text.slice(start);
  const paragraph = body.search(/\r?\n[ \t]*\r?\n/);
  if (paragraph > 0 && paragraph <= 480) return start + paragraph;
  // Bound oversized opening paragraphs without splitting a surrogate pair.
  const head = Array.from(body).slice(0, 400).join('');
  const sentence = [...head.matchAll(/[.!?。！？](?=\s)/gu)].pop();
  if (sentence && sentence.index >= 100) return start + sentence.index + 1;
  const word = head.lastIndexOf(' ');
  return start + (word >= 200 ? word : head.length);
 }
 function prepare(article) {
  const body = article.querySelector('.verbatim');
  if (!body || article.querySelector('.statement-toggle')) return;
  const text = body.textContent;
  const cut = previewEnd(text);
  if (!cut) return;
  const rest = document.createElement('span');
  rest.id = 'statement-rest-' + (++sequence);
  rest.className = 'statement-rest';
  rest.textContent = text.slice(cut);
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'statement-toggle';
  button.setAttribute('aria-controls', rest.id);
  const label = article.dataset.kind === 'followup' ? 'Read full follow-up' : 'Read full reply';
  function setOpen(open) {
   rest.hidden = !open;
   button.setAttribute('aria-expanded', String(open));
   button.textContent = open ? 'Show less' : label;
  }
  button.addEventListener('click', () => {
   const expanding = rest.hidden;
   setOpen(expanding);
   if (!expanding && article.getBoundingClientRect().top < 0) {
    article.scrollIntoView({block:'start',behavior:'instant'});
   }
  });
  setOpen(false);
  body.replaceChildren(document.createTextNode(text.slice(0,cut)),rest);
  body.after(button);
 }
 window.prepareStatement = prepare;
 document.querySelectorAll('.reply .statement').forEach(prepare);
})();
