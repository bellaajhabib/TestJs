// @vitest-environment jsdom
import { test, expect } from 'vitest';

test('submitting the form displays the sum without navigating', async () => {
  document.body.innerHTML = `
    <form action="/calculate" method="POST">
      <input name="num1" value="2" />
      <input name="num2" value="3" />
      <button>Calculate</button>
    </form>
    <div id="result"></div>
  `;

  await import('../app.js');

  const event = new Event('submit', { bubbles: true, cancelable: true });
  const submitted = document.querySelector('form').dispatchEvent(event);

  expect(submitted).toBe(false);
  expect(document.getElementById('result').textContent).toBe('Result: 5');
});
