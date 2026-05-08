module.exports = {
    testDir: './tests',
    timeout: 30 * 1000,
    use: {
        headless: false,
        baseURL: 'http://127.0.0.1:5500/D15/iframedemo/html/', // local server
    },
};