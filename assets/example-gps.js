import {inspectGPS} from './gps-reader.js';

// Only fetch the two public clips after the visitor asks for the demo.
// User files are handled on /gps-check/, which keeps connect-src 'none'.
const demo = document.querySelector('[data-pair]');
const labels = JSON.parse(demo.dataset.pair);
const button = demo.querySelector('button');
const message = demo.querySelector('[role=status]');
const samples = [...demo.querySelectorAll('a[download]')];
let task;
async function examine(link, signal) {
  const response = await fetch(link.href, {credentials:'omit', referrerPolicy:'no-referrer', mode:'same-origin', signal});
  if (!response.ok || response.status !== 200) throw new Error('Sample unavailable');
  const file = await response.blob();
  const status = await inspectGPS(file, signal);
  return status.kind === 'video' ? status.result : 'unknown';
}
button.addEventListener('click', async () => {
  const request = new AbortController();
  task = request;
  button.disabled = true;
  message.textContent = labels.busy;
  const timer = setTimeout(() => request.abort(), 30000);
  try {
    const states = await Promise.all(samples.map(a => examine(a, request.signal)));
    if (task !== request) return;
    samples.forEach((link, i) => {
      link.parentElement.querySelector('strong').textContent = labels[states[i]];
    });
    message.textContent = states.includes('unknown') ? labels.error :
      samples.map((link,i) => link.download + ' · ' + labels[states[i]]).join(' / ');
  } catch {
    if (task === request) message.textContent = labels.error;
  } finally {
    clearTimeout(timer);
    request.abort();
    if (task === request) {
      button.disabled = false;
      task = null;
    }
  }
});
window.addEventListener('pagehide', () => {
  if (task) task.abort();
  task = null;
  button.disabled = false;
  message.textContent = '';
});
button.hidden = false;
