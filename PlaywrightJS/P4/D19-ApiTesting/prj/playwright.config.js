const { defineConfig } = require('@playwright/test');

module.exports = defineConfig({
  testDir: './tests',
  retries:1,
  timeout: 30_000,
  workers:3,
  reporter: [
    ['html', { open: 'never' }],
    ['allure-playwright']
  ],

  reporter: [['html', { open: 'never' }]],

  use: {
    baseURL: 'https://jsonplaceholder.typicode.com',
     headless: false, // sample fake API
  },
   projects: [
    {
      name: 'Chromium',
      use: { browserName: 'chromium' },
    },
   
  ],

});
