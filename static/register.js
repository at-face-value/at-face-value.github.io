(() => {
  const root = document.getElementById('signed-replies');
  if (!root) return;

  const service = 'https://afv-author-replies.sergei-v-alexeev.workers.dev';
  const query = '?id=' + encodeURIComponent(root.dataset.id);
  const plain = document.getElementById('plain-replies');
  const direct = document.getElementById('direct-reply');
  const editions = JSON.parse(root.dataset.editions);

  function element(tag, text, className) {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    if (className) node.className = className;
    return node;
  }

  function link(text, href) {
    const node = element('a', text);
    node.href = href;
    return node;
  }

  function timestamp(value) {
    const time = element('time', value.replace('T', ' ').replace(/(?:\.000)?Z$/, ' UTC'));
    time.dateTime = value;
    return time;
  }

  function disclosure(label) {
    const details = element('details', '', 'register-disclosure');
    details.append(element('summary', label));
    return details;
  }

  function wording(reply) {
    const body = element('p', reply.body, 'verbatim');
    body.dir = 'auto';
    return body;
  }

  function appendText(node, reply) {
    node.append(wording(reply));
    if (reply.pdf) {
      const pdf = link('Supporting PDF', service + '/file?id=' + encodeURIComponent(reply.id));
      pdf.rel = 'noreferrer';
      const line = element('p', '', 'small');
      line.append(pdf);
      node.append(line);
    }
  }

  function textLabel(reply) {
    return reply.revision ? (reply.revision === 1 ? 'Original reply' : 'Revision ' + (reply.revision - 1)) : 'Published wording';
  }

  function author(reply, current) {
    const article = element('article', '', 'register-author');
    article.id = 'reply-' + reply.id;
    const title = element('h4', reply.name);
    title.dir = 'auto';
    const capacity = reply.team_name ? 'Representative for ' + reply.team_name : reply.capacity || 'Capacity unknown';
    const meta = element('p', capacity + ' · ', 'small');
    meta.append(reply.revision ? textLabel(reply) : 'Revision history unknown', ' · ');
    meta.append(timestamp(reply.created));
    article.append(title, meta);
    if (reply.subject) {
      const subject = element('p', reply.subject, 'register-subject');
      subject.dir = 'auto';
      article.append(subject);
    }
    if (current) { appendText(article, reply); window.prepareStatement?.(article); }
    return article;
  }

  function response(note, answered, current) {
    const article = element('section', '', 'register-response');
    article.id = 'note-' + note.id;
    const meta = element('p', 'Responding to ' + answered.name + ' · ', 'small');
    meta.append(link(textLabel(answered), '#reply-' + answered.id), ' · ', timestamp(note.created));
    article.append(element('h5', 'At Face Value'), meta, wording(note));
    article.dataset.kind = 'followup';
    window.prepareStatement?.(article);
    if (!current) {
      const exact = disclosure('Read the exact wording answered');
      appendText(exact, answered);
      article.append(exact);
    }
    return article;
  }

  function thread(topic, head, byId, current) {
    const row = element('li', '', 'register-thread');
    const article = author(head, current);
    row.append(article);

    // Follow only visible, explicit predecessor links within this target.
    const history = [];
    const seen = new Set([head.id]);
    for (let prior = byId.get(head.previous); prior && !seen.has(prior.id); prior = byId.get(prior.previous)) {
      history.push(prior);
      seen.add(prior.id);
    }
    if (head.revision > 1 && !history.length) {
      article.append(element('p', 'Previous wording unavailable.', 'small'));
    }
    if (!current || history.length) {
      const count = history.length;
      const files = !head.pdf && history.some(r => r.pdf) ? ' · PDF in earlier version' : '';
      const earlier = disclosure(current ? (count === 1 ? 'View original reply' : 'View ' + count + ' earlier versions of this reply') + files : 'Published history');
      if (!current) {
        article.append(element('p', 'A later revision is unavailable.', 'small'));
        const text = element('div', '', 'register-earlier');
        appendText(text, head);
        earlier.append(text);
      }
      for (const reply of history) {
        const text = element('div', '', 'register-earlier');
        text.id = 'reply-' + reply.id;
        const meta = element('p', textLabel(reply) + ' · ', 'small');
        meta.append(timestamp(reply.created));
        text.append(meta);
        if (reply.revision > 1 && !byId.has(reply.previous)) {
          text.append(element('p', 'Previous wording unavailable.', 'small'));
        }
        appendText(text, reply);
        earlier.append(text);
      }
      article.append(earlier);
    }
    for (const reply of [head, ...history]) {
      for (const note of reply.notes || []) row.append(response(note, reply, current && reply === head));
    }
    topic.append(row);
  }

  function renderGroup(group, container) {
    const first = group[0];
    const section = element('section', '', 'register-topic');
    const heading = element('h3');
    heading.append(link((first.label || 'Finding unspecified') + ' · Version ' + first.version,
      'v' + first.version + '.html' + (first.finding ? '#' + first.finding : '')));
    section.append(heading);
    const rows = element('ul', '', 'register-thread-list');
    const byId = new Map(group.map(reply => [reply.id, reply]));
    const predecessors = new Set(group.map(reply => reply.previous));
    for (const head of group.filter(reply => !predecessors.has(reply.id))) {
      // revised also covers a successor that moderation has made unavailable.
      thread(rows, head, byId, !head.revised);
    }
    section.append(rows);
    container.append(section);
  }

  function revealLinkedHistory() {
    const target = document.getElementById(location.hash.slice(1));
    if (!target || !root.contains(target)) return;
    for (let parent = target.closest('details'); parent; parent = parent.parentElement.closest('details')) {
      parent.open = true;
    }
  }

  function render(data) {
    if (data.work.id !== root.dataset.id || !Array.isArray(data.targets) || !Array.isArray(data.replies)) {
      throw new Error('Unexpected register');
    }
    const verified = new Map(editions.filter(edition => data.targets.some(target =>
      target.finding === '' && target.version === edition.version && target.digest === edition.digest
    )).map(edition => [edition.version, edition.digest]));
    if (!verified.size) throw new Error('Unverified register');

    const targets = data.targets.filter(target => verified.get(target.version) === target.digest);
    const replies = data.replies.filter(reply => verified.has(reply.version) && (
      reply.finding == null || targets.some(target => target.version === reply.version &&
        target.finding === reply.finding && target.digest === reply.digest && target.label === reply.label)
    ));
    const complete = data.work.version === Number(root.dataset.version) && verified.size === editions.length &&
      replies.length === data.replies.length && targets.length === data.targets.length;
    const groups = new Map();
    for (const reply of replies) {
      const key = JSON.stringify([reply.version, reply.finding ?? null]);
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(reply);
    }
    const content = document.createDocumentFragment();
    if (!complete) content.append(element('p', 'Showing replies for verified record versions.', 'small'));
    if (complete && !groups.size && !root.parentElement.querySelector('.statement')) {
      content.append(element('p', 'No signed replies have been published.', 'small'));
    }
    const ordered = [...groups.values()].sort(([a], [b]) => b.version - a.version);
    for (const group of ordered) renderGroup(group, content);
    root.replaceChildren(content);
    plain.hidden = complete;
    direct.hidden = !(complete && data.ready && data.work.available);
    revealLinkedHistory();
    const target = document.getElementById(location.hash.slice(1));
    if (target && root.contains(target)) target.scrollIntoView({block:'start'});
  }

  root.textContent = 'Loading signed replies…';
  addEventListener('hashchange', revealLinkedHistory);
  fetch(service + '/record' + query, {
    credentials: 'omit',
    referrerPolicy: 'no-referrer',
    signal: AbortSignal.timeout(12000)
  })
    .then(result => {
      if (!result.ok) throw new Error('Register unavailable');
      return result.json();
    })
    .then(render)
    .catch(() => {
      root.textContent = 'Signed replies are temporarily unavailable.';
    });
})();
