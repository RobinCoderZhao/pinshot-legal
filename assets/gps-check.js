import {inspectGPS} from './gps-reader.js';

const panel = document.querySelector('[data-gps-check]');
const get = selector => panel.querySelector(selector);
const picker = get('input[type=file]');
const prompt = get('.gps-prompt');
const drop = get('.gps-drop');
const results = get('.gps-results');
const status = get('[role=status]');
const rows = get('ol');
const guidance = get('.gps-advice');
const clear = get('[data-clear]');
const labels = JSON.parse(panel.dataset.gpsCheck);
let running;
const maxFiles = 12;

// This page has no upload endpoint. Do not send analytics, filenames or results
// to the network, and do not persist selections when leaving the page.
function reset(focus = false) {
  running?.abort();
  running = undefined;
  picker.value = '';
  drop.classList.remove('is-over');
  rows.replaceChildren();
  guidance.textContent = '';
  status.textContent = '';
  results.hidden = true;
  rows.removeAttribute('aria-busy');
  get('.gps-result-links').hidden = true;
  prompt.hidden = false;
  if (focus) picker.focus();
}
function begin() {
  reset();
  prompt.hidden = true;
  results.hidden = false;
  status.textContent = labels.checking;
  // Focus once, before any async reads. Tab can then reach the result links.
  status.focus({preventScroll:true});
  rows.setAttribute('aria-busy', 'true');
}
function show(items, demo = false) {
  const count = items.filter(x => x.result === 'present').length;
  for (const [i, item] of items.entries()) {
    const row = document.createElement('li');
    const kind = document.createElement('span');
    const badge = document.createElement('strong');
    kind.textContent = String(i + 1).padStart(2,'0') + '  ·  ' + labels[item.kind];
    row.className = 'gps-' + item.result;
    badge.textContent = labels[item.result];
    row.append(kind, badge);
    rows.append(row);
  }
  rows.removeAttribute('aria-busy');
  status.textContent = (demo ? labels.sample + ' · ' : '') +
    labels.summary.replace('{found}', count).replace('{total}', items.length);
  const missing = items.some(x => x.result === 'absent');
  const unknown = items.some(x => x.result === 'unknown');
  get('[data-missing]').hidden = !missing;
  get('[data-found]').hidden = !count;
  get('[data-unknown]').hidden = !unknown;
  get('[data-install]').hidden = !missing;
  get('.gps-result-links').hidden = false;
  guidance.textContent = [
    missing ? labels.ifMissing : count ? labels.ifFound : '',
    unknown ? labels.ifUnknown : ''
  ].filter(Boolean).join(' ');
}
async function scan(input) {
  if (!input.length) return;
  const files = input.length <= maxFiles ? Array.from(input) : null;
  begin();
  if (!files) {
    status.textContent = labels.limit;
    rows.removeAttribute('aria-busy');
    return;
  }
  const job = new AbortController();
  running = job;
  const output = [];
  for (const file of files) {
    status.textContent = labels.checking + ' ' + (output.length + 1) + ' / ' + files.length;
    output.push(await inspectGPS(file, job.signal));
    if (job.signal.aborted) return;
  }
  show(output);
  running = undefined;
}
clear.addEventListener('click', () => reset(true));
picker.addEventListener('change', () => scan(picker.files));
get('[data-example]').addEventListener('click', () => {
  begin();
  show([{kind:'jpeg',result:'present'}, {kind:'jpeg',result:'absent'}, {kind:'video',result:'absent'}], true);
});
drop.addEventListener('dragover', event => {
  event.preventDefault();
  drop.classList.add('is-over');
});
drop.addEventListener('dragleave', () => drop.classList.remove('is-over'));
drop.addEventListener('drop', event => {
  event.preventDefault();
  drop.classList.remove('is-over');
  scan(event.dataTransfer.files);
});
// Dropping elsewhere should neither open a private file nor replace the page.
for (const type of ['dragover','drop']) document.addEventListener(type, event => event.preventDefault());
window.addEventListener('pagehide', () => reset());
window.addEventListener('pageshow', event => { if (event.persisted) reset(); });
reset();
get('[data-inactive]').hidden = true;
