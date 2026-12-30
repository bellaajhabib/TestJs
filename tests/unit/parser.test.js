import { expect, it } from 'vitest';
import { extractNumbers } from '../../src/parser.js';

it('reads fields by name in calculator order and preserves raw values', () => {
  const data = new FormData();
  data.set('num2', ' 03 ');
  expect(extractNumbers(data)).toEqual([null, ' 03 ']);
  data.set('num1', '0');
  expect(extractNumbers(data)).toEqual(['0', ' 03 ']);
});
