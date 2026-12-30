import { expect, it } from 'vitest';
import { transformToNumber } from '../../src/util/numbers.js';

it('converts an integer string to a number', () => {
  const input = '1';
  const result = transformToNumber(input);

  expect(result).toBe(1);
});

it('preserves the sign and fractional part of a decimal surrounded by spaces', () => {
  expect(transformToNumber(' -1.25 ')).toBe(-1.25);
});

it('returns NaN for non-numeric text', () => {
  const input = 'invalid';
  const result = transformToNumber(input);

  expect(result).toBeNaN();
});

it('returns NaN when a number has a text suffix', () => {
  expect(transformToNumber('12px')).toBeNaN();
});
