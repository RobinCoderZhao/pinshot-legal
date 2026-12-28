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
  const message = !valid ? strings.invalid : folder.checked ? strings.folder :
    remaining >= 0 ? strings.enough : strings.limited;
  result.textContent = message.replace('{free}', String(free))
    .replace('{remain}', String(Math.abs(remaining)));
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
