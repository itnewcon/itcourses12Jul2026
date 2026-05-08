const { defineConfig } = require('@playwright/test');


module.exports = defineConfig({
  use: {
    headless: true,
    screenshot: 'on',          // Automatically capture screenshot on failure
    video: 'on',               // Record video for each test
    trace: 'retain-on-failure' // Retain trace only if test fails
  },
  reporter: [
    ['list'],
    ['html', { outputFolder: 'html-report', open: 'never' }],
    ['allure-playwright']
  ],
  outputDir: 'test-results/' // Output folder for videos, screenshots, traces
});
