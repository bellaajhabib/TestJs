// @vitest-environment jsdom
import { beforeEach, expect, it, vi } from 'vitest';
import html from '../../index.html?raw';

beforeEach(async () => {
  vi.restoreAllMocks();
  vi.resetModules();
  document.body.innerHTML = new DOMParser().parseFromString(html, 'text/html').body.innerHTML;
  await import('../../app.js');
});

function submit(first, second) {
  const form = document.querySelector('form');
  form.elements.num1.value = first;
  form.elements.num2.value = second;
  const event = new Event('submit', { bubbles: true, cancelable: true });
  expect(form.dispatchEvent(event)).toBe(false);
  expect(event.defaultPrevented).toBe(true);
  return document.querySelector('#result').textContent;
}

it.each([
  ['2', '3', '5'],
  [' -2.5 ', '4', '1.5'],
  ['0', '0', '0'],
  ['', '3', 'Invalid input - must not be empty.'],
  ['2', '   ', 'Invalid input - must not be empty.'],
  ['abc', '1', 'Invalid number input.'],
  ['1', '2abc', 'Invalid number input.'],
])('submits "%s" and "%s"', (first, second, expected) => {
  expect(submit(first, second)).toBe('Result: ' + expected);
});

it('replaces a previous sum with an error when a field is cleared', () => {
  const form = document.querySelector('form');
  const calculate = form.querySelector('button');
  const result = document.querySelector('#result');

  form.elements.num1.value = '2';
  form.elements.num2.value = '3';
  calculate.click();
  expect(result.textContent).toBe('Result: 5');

  form.elements.num2.value = '';
  calculate.click();
  expect(result.textContent).toBe('Result: Invalid input - must not be empty.');
});

it('replaces an error after correcting the input', () => {
  expect(submit('x', '2')).toBe('Result: Invalid number input.');
  expect(submit('3', '2')).toBe('Result: 5');
});

// The current validators never emit these legacy status messages.
it.each([
  ['invalid', 'Invalid input. You must enter valid numbers.'],
  ['no-calc', ''],
])('handles the legacy %s status', async (status, expected) => {
  expect(submit('1', '2')).toBe('Result: 3');
  vi.spyOn(await import('../../src/math.js'), 'add').mockImplementationOnce(() => {
    throw new Error(status);
  });
  expect(submit('1', '2')).toBe(expected);
});
