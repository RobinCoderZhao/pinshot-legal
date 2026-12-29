// The two numbers belong to this page only. Do not read a library or query an account.
const calculator = document.querySelector('[data-allowance]');
const selected = calculator.querySelector('[data-selected]');
const left = calculator.querySelector('[data-left]');
const folder = calculator.querySelector('[value="folder"]');
const progress = calculator.querySelector('progress');
const result = calculator.querySelector('output');
const strings = JSON.parse(calculator.dataset.allowance);

function refreshAllowance() {
  const n = selected.valueAsNumber;
  const free = left.valueAsNumber;
  const valid = selected.validity.valid && left.validity.valid &&
    Number.isSafeInteger(n) && Number.isSafeInteger(free);
  const remaining = free - n;
  const state = !valid ? 'invalid' : folder.checked ? 'folder' :
    remaining >= 0 ? 'enough' : free ? 'limited' : 'empty';
  result.textContent = strings[state].replace('{free}', String(free))
    .replace('{remain}', String(Math.abs(remaining)));
  calculator.querySelector('[data-next]').hidden = !valid;
  calculator.querySelector('[data-enough]').hidden = state !== 'enough';
  calculator.querySelector('[data-limited]').hidden = state !== 'limited' && state !== 'empty';
  calculator.querySelector('[data-folder]').hidden = state !== 'folder';
  progress.hidden = !valid || folder.checked || !free;
  progress.max = valid && free ? free : 20;
  progress.value = valid ? Math.min(n,free) : 0;
}
calculator.addEventListener('input', refreshAllowance);
calculator.addEventListener('change', refreshAllowance);
window.addEventListener('pageshow', refreshAllowance);
refreshAllowance();
calculator.hidden = false;
calculator.parentElement.querySelector('.gps-comparison').hidden = true;
