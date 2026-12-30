import { expect, it } from 'vitest';
import { validateNumber, validateStringNotEmpty } from '../../src/util/validation.js';

it('distinguishes blank input from zero', () => {
  expect(() => validateStringNotEmpty('  ')).toThrow('Invalid input - must not be empty.');
  expect(() => validateStringNotEmpty(' 0 ')).not.toThrow();
});

it('rejects NaN and accepts zero and negative numbers', () => {
  expect(() => validateNumber(NaN)).toThrow('Invalid number input.');
  expect(() => validateNumber(0)).not.toThrow();
  expect(() => validateNumber(-1)).not.toThrow();
});
