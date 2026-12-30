import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    globals: true,
    include: ['tests/{unit,integration}/**/*.test.js'],
    coverage: {
      include: ['app.js', 'src/**/*.js'],
    },
  },
});
