import { expect, it } from 'vitest';
import { transformToNumber } from '../../src/util/numbers.js';

it('converts signed decimals and rejects partially numeric strings as NaN', () => {
  expect(transformToNumber(' -1.25 ')).toBe(-1.25);
  expect(transformToNumber('12px')).toBeNaN();
});
