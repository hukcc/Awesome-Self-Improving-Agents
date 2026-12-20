'use strict';

const labels = {
  memory: 'Memory and reusable skills',
  harness: 'Harness and code evolution',
  weights: 'Model updates',
  evaluation: 'Evaluation and limits'
};
const byId = id => document.getElementById(id);
const search = byId('search');
const year = byId('year');
const code = byId('code');
const sort = byId('sort');
const base = new URL(location.pathname, location.origin);
const query = new URLSearchParams(location.search);
const collection = [];
let category = Object.hasOwn(labels, query.get('category')) ? query.get('category') : '';
let selected = query.get('paper') || '';
let focusOnly = !selected && query.get('rsi') === '1';
let timer;

function element(tag, text) {
  const node = document.createElement(tag);
  node.textContent = text;
  return node;
}

function link(text, href) {
  const node = element('a', text);
  node.href = href;
  return node;
}

function message(text) {
  clearTimeout(timer);
  byId('notice').textContent = text;
  timer = setTimeout(() => { byId('notice').textContent = ''; }, 2200);
}

async function copy(url) {
  try {
    await navigator.clipboard.writeText(url);
    message('Link copied');
  } catch {
    window.prompt('Copy this link', url);
  }
}

// A paper link is independent of the filters used to find it.
function recordUrl(id) {
  const url = new URL(base);
  url.searchParams.set('paper', id);
  return url.href;
}

function syncURL() {
  const url = new URL(base);
  const q = url.searchParams;
  if (selected) {
    q.set('paper', selected);
  } else {
    if (focusOnly) q.set('rsi', '1');
    if (search.value.trim()) q.set('q', search.value.trim());
    if (category) q.set('category', category);
    if (year.value) q.set('year', year.value);
    if (code.checked) q.set('code', '1');
    if (sort.value !== 'rsi') q.set('sort', sort.value);
  }
  if (url.href !== location.href) history.replaceState(null, '', url);
}

function paperCard(paper) {
  const card = document.createElement('article');
  const meta = document.createElement('div');
  meta.className = 'meta';
  const topic = link(labels[paper.category], '?category=' + paper.category);
  topic.className = paper.category;
  if (paper.rsi) {
    const badge = link('RSI · ' + String(paper.rsi.order).padStart(2, '0'), '?rsi=1');
    badge.className = 'rsi';
    meta.append(badge);
  }
  meta.append(topic, element('span', paper.year));
  if (paper.name && !paper.title.toLowerCase().startsWith(paper.name.toLowerCase())) {
    meta.append(element('strong', paper.name));
  }

  const heading = document.createElement('h2');
  heading.append(link(paper.title, paper.url));

  const resources = document.createElement('div');
  resources.className = 'actions';
  resources.append(link('arXiv ' + paper.id, paper.url));
  if (paper.code) resources.append(link('Code ↗', paper.code));
  const button = element('button', 'Copy link');
  button.type = 'button';
  button.className = 'copy';
  button.setAttribute('aria-label', 'Copy link to ' + (paper.name || paper.title));
  button.addEventListener('click', () => copy(recordUrl(paper.id)));
  resources.append(button);
  card.append(meta, heading);
  if (paper.rsi) {
    const question = element('p', paper.rsi.question);
    question.className = 'question';
    card.append(question);
  }
  card.append(element('p', paper.summary), resources);
  return card;
}

function render() {
  for (const id of ['focus', 'browse']) {
    const tab = byId(id);
    if (id === (focusOnly ? 'focus' : 'browse')) tab.setAttribute('aria-current', 'page');
    else tab.removeAttribute('aria-current');
  }
  const terms = search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
  const matching = collection.filter(p =>
    (!focusOnly || p.rsi) &&
    (!year.value || String(p.year) === year.value) &&
    (!code.checked || p.code) &&
    terms.every(term => p.index.includes(term))
  );

  for (const button of byId('topics').children) {
    const key = button.dataset.key;
    button.setAttribute('aria-pressed', String(key === category && !selected));
    button.querySelector('span').textContent = key
      ? matching.filter(p => p.category === key).length
      : matching.length;
  }

  const records = matching.filter(p => (!category || category === p.category) &&
    (!selected || selected === p.id));
  records.sort((a, b) => {
    if (sort.value === 'rsi') {
      const delta = (a.rsi?.order ?? collection.length + 1) - (b.rsi?.order ?? collection.length + 1);
      if (delta) return delta;
    }
    if (sort.value === 'title') return a.title.localeCompare(b.title, 'en');
    // Modern arXiv identifiers sort by first submission month and serial number.
    return a.id.localeCompare(b.id) * (sort.value === 'oldest' ? 1 : -1);
  });

  byId('count').textContent = records.length + ' of ' + collection.length + ' papers';
  byId('papers').replaceChildren(...records.map(paperCard));
  byId('empty').hidden = records.length !== 0;
  byId('empty').querySelector('h2').textContent = selected ? 'Paper not found' : 'No matching papers';
  sort.hidden = Boolean(selected);
  syncURL();
}

function initialize(papers) {
  for (const p of papers) {
    if (!Object.hasOwn(labels, p.category) || !/^\d{4}\.\d{4,5}$/.test(p.id) ||
        p.url !== 'https://arxiv.org/abs/' + p.id ||
        (p.code && !/^https:\/\/github\.com\//.test(p.code))) {
      throw new Error('Invalid paper record');
    }
    const focusText = p.rsi ? 'RSI recursive self-improvement ' + p.rsi.question : '';
    const index = [focusText, p.name, p.title, p.year, p.id, p.summary, p.url, p.code, labels[p.category]]
      .join(' ').toLowerCase();
    collection.push({...p, index});
  }
  if (!collection.length) throw new Error('Empty paper list');
  const years = [...new Set(collection.map(p => p.year))].sort((a, b) => b - a);
  const countWithCode = collection.filter(p => p.code).length;
  const rsiCount = collection.filter(p => p.rsi).length;
  byId('stats').textContent = rsiCount + ' RSI picks · ' + collection.length + ' papers · ' + countWithCode + ' with code · ' +
    years.at(-1) + '–' + years[0];
  byId('loading').hidden = true;
  if (query.get('tab') === 'guide') return;

  for (const key of ['', ...Object.keys(labels)]) {
    const button = element('button', labels[key] || 'All topics');
    button.dataset.key = key;
    button.type = 'button';
    button.append(element('span', ''));
    button.addEventListener('click', () => {
      category = key;
      selected = '';
      render();
    });
    byId('topics').append(button);
  }
  for (const value of years) year.add(new Option(value, value));
  if (selected) {
    category = '';
  } else {
    search.value = query.get('q') || '';
    code.checked = query.get('code') === '1';
    if (years.some(y => String(y) === query.get('year'))) year.value = query.get('year');
    if (['newest', 'oldest', 'title'].includes(query.get('sort'))) sort.value = query.get('sort');
  }
  const changed = () => { selected = ''; render(); };
  search.addEventListener('input', changed);
  for (const el of [year, code, sort]) el.addEventListener('change', changed);
  for (const reset of document.querySelectorAll('.reset')) {
    reset.addEventListener('click', () => {
      category = search.value = year.value = '';
      code.checked = false;
      sort.value = 'rsi';
      focusOnly = false;
      changed();
      search.focus();
    });
  }
  byId('share').addEventListener('click', () => copy(location.href));
  render();
  byId('catalog').hidden = false;
}

const showGuide = query.get('tab') === 'guide';
if (showGuide) byId('read').setAttribute('aria-current', 'page');
byId('guide').hidden = !showGuide;
byId('loading').hidden = showGuide;
fetch('data/papers.json', {cache: 'no-cache'})
  .then(response => {
    if (!response.ok) throw new Error('Could not fetch papers');
    return response.json();
  })
  .then(initialize)
  .catch(() => {
    if (showGuide) return;
    const status = byId('loading');
    status.hidden = false;
    status.replaceChildren('The catalog could not load. ',
      link('Read the papers on GitHub', 'https://github.com/hukcc/Awesome-Self-Improving-Agents#readme'));
  });
