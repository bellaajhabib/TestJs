import { it, expect } from 'vitest';
import { add } from './math.js';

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

