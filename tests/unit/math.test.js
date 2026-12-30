import { it, expect } from 'vitest';
import { add } from '../../src/math.js';

it('should summarize all number values in an array', () => {
  // Arrange
  const numbers = [1, 2, 3];

  // Act
  const result = add(numbers);

  // Assert
  expect(result).toBe(6);
});

it('adds positive and negative numbers', () => {
  // Arrange
  const numbers = [2, -3, 5];

  // Act
  const result = add(numbers);

  // Assert
  expect(result).toBe(4);
});

it('should summarize numbers reduce', () => {
   const numbers = [1, 2, 3];
   const expectedResult = numbers.reduce(
       (a, b) => a + b,0) ;
   const result = add(numbers);
   expect(result).toBe(expectedResult);
});

it('should yield Nan if a least one invalid number is provided', () => {
    const numbers = [1, 2, 3];
    const inputs = ['invalid',1];
    const result = add(inputs);
    expect(result).toBeNaN();
});

it('it yield 0 if an empty number is provided', () => {
    const inputs = [''];

    const result = add(inputs);

    expect(result).toBe(0);
})

it('should handle floating-point precision safely', () => {
    const inputs = [0.1, 0.2];

    const result = add(inputs);

    expect(result).toBeCloseTo(0.3, 5);
});

it('should convert numeric strings before adding them', () => {
    const inputs = ['2', '3', 4];

    const result = add(inputs);

    expect(result).toBe(9);
});

it.each([
  ['an empty array', [], 0],
  ['a single number', [42], 42],
  ['only zeros', [0, 0, 0], 0],
  ['negative numbers', [-1, -2, -3], -6],
  ['whitespace', ['   ', 5], 5],
  ['null inside the array', [null, 5], 5],
  ['booleans', [true, false, 5], 6],
  ['positive infinity', [1, Infinity], Infinity],
])('sums %s', (_, inputs, expected) => {
  expect(add(inputs)).toBe(expected);
});

it.each([
  ['undefined', [undefined, 5]],
  ['NaN', [1, NaN, 3]],
  ['opposite infinities', [Infinity, -Infinity]],
])('returns NaN for an array containing %s', (_, inputs) => {
  expect(add(inputs)).toBeNaN();
});

it('sums a large array', () => {
  expect(add(Array(10000).fill(1))).toBe(10000);
});

it('leaves the original values and their order unchanged', () => {
  const inputs = ['3', 1, 2];
  add(inputs);
  expect(inputs).toEqual(['3', 1, 2]);
});

it('throws a TypeError when the array itself is null', () => {
  expect(() => add(null)).toThrow(TypeError);
});

it('throws a TypeError when called without an argument', () => {
  expect(() => add()).toThrow(TypeError);
});
