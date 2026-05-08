Till now we were writing simle tests
But today we understand what is happening behind the scenes

When you run a test:
    Browser Opens
    New Session is created
    Pages are managed

Today we learn:
    Different browsers in playwright
    Browser context
    Headless vs Headed mode
    Handling multiple pages (tabs)

Learning Objectives 
    Understand browser types
    Understand browser context concept
    Know difference between headless and headed
    Handle multiple tabs/ pages
    Write multi-page automation

Supported Browsers
    Playwright Supports:
        Chromium
            Base for Chrome and Edge
            Most commonly used
            Fast Execution

        Firefox
            Good for cross-browser testing

        WebKit
            Used by Safari
            Important for iOS testing

        Why multiple browsers ? 
            To ensure applications works everywhere

    Browser context
        Concept
            Browser Context = Incognito Session

        Each context is:
            Isolated
            Independent
            No shared cookies/ storage

        Open Chrome Incognito -> New session
        Open another Incognito -> Completely separate

    Why Context is Powerful ?
        Run tests in isolation
        Avoid login conflicts
        Simulate multiple users


    Example:
        import { test, chromium } from '@playwright/test';

        test('Browser Context Example', async () => {
            const browser = await chromium.launch();

            const context1 = await browser.newContext();
            const page1 = await context1.newPage();
            await page1.goto("https://example.com");

            const context2 = await browser.newContext();
            const page2 = await context2.newPage();
            await page2.goto("https://example.com");

            await browser.close();

        });


        Run:
            npx playwright test

            npx playwright test --headed


Real Automation Use Cases
    Login with multiple users
    Testing chat applications
    Testing admin vs user
    Testing payment flows
    Cross-browser testing    

Common Mistakes
    Confusing page and context
    Not waiting for new tab
    Running everything in one context
    Not closing browser                    


Interview Questions
    What is browser context?
    Difference between context and page?
    What is headless mode?
    How do you handle multiple tabs?
    Why use multiple contexts?

Browser is the container, context is the session, and page is the tab    