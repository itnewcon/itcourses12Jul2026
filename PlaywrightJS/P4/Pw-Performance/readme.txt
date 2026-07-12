Performance Testing with Playwright

Today we will learn,
    Capturing page load time
    Evaluating Browser Performance Metrics

Measure website performance
Capture page load timings
Analyze Browser performance metrics

Google → loads in less than 2 seconds
Amazon → product page loads quickly
Banking applications → transactions should respond fast
Food delivery apps → order tracking should update instantly [ kafka ]

Performance testing measures:
    Speed
    Responsiveness
    Stability

    of an application

Types of Performance Metrics

Metric
    Load TIme
    DOM Concet Loaded - HTML Loaded
    First Paint - First content visible
    First Contentful Paint  - First text / image appears
    Network Requests - API calls made
    Response Time - Server response speed

Why Playwright for Performance Testing ?
    Playwright provides access to:
        Browser APIs
        Timing APIs
        Network Monitoring
        Parallel Execution

    Useful for:
        Frontend Performance
        Smoke Performance Checks
        Load Observation

Architecture
    User
        ↓
    Browser
        ↓
    Playwright
        ↓
    Performance APIs
        ↓
    Metrics Report    


Hands-On 

Setup Environment from Scratch

Create Project Folder

Open VSCode and Project Folder

Initailize Node Project

Install Playwright

Install Browser


Practical 1
    Capturing Page Load Times

    Concept
        DNS Lookup
        ↓
        TCP Connection
        ↓
        Server Response
        ↓
        HTML Download
        ↓
        CSS Download
        ↓
        JavaScript Download
        ↓
        Page Render

        Total duration = Page Load Time

    Create Test Folder
        tests
        tests\pageLoad.spec.js

        const { test } = require('@playwright/test');

            test('Capture Page Load Time', async ({ page }) => {

                const startTime = Date.now();
                await page.goto("https://www.google.com");
                const endTime = Date.now();

                const loadTime = endTime -startTime;
                console.log("Page Load Time: $(loadTIme) ms");
            });   


Practical 2  - performance ? DNS, Connection, Response, Render
    Using Playwright Native Timing
        tests\navigationTiming.spec.js

        const { test } = require('@playwright/test');

            test('Capture Page Load Time', async ({ page }) => {
                await page.goto("https://www.google.com");
                const timing = await page.evaluate(() => {
                        return JSON.stringify(
                            performance.getEntriesByType('navigation')
                        );
                });

                console.log(timing);

            });




Evaluating Browser Performance Metrics
    Create File
        tests\browserMetrics.spec.js

        const { test } = require('@playwright/test');

        test('Browser Metrics', async ({ page }) => {

            await page.goto('https://www.google.com');

                const metrics = await page.evaluate(() => {

                const navigation =
                    performance.getEntriesByType('navigation')[0];

                    return {
                        DOMLoaded:   // HTML Fully parsed
                            navigation.domContentLoadedEventEnd,
                        LoadComplete:  // everything loaded
                            navigation.loadEventEnd,

                        ResponseStart:
                            navigation.responseStart

                        ResponseEnd:
                            navigation.responseEnd
                    };

                        console.log(metrics);
            });

        {
            DOMLoaded: 845,
            LoadComplete: 1200,
            ResponseStart: 250,
            ResponseEnd: 400
        }


Practical 4
    Measure First Contentful Paint (FCP)
Create File
    tests/fcp.spec.js
Code
    const { test } = require('@playwright/test');

    test('First Contentful Paint', async ({ page }) => {

        await page.goto('https://www.google.com');

        const paintMetrics = await page.evaluate(() => {

            const paints =
                performance.getEntriesByType('paint');

            return paints;

        });

        console.log(paintMetrics);

    });

