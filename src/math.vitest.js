import { test, expect } from 'vitest';
import { add } from './math.js';

test('adds positive and negative numbers', () => {
  expect(add([2, -3, 5])).toBe(4);
});

test('returns zero for an empty list', () => {
  expect(add([])).toBe(0);
});
