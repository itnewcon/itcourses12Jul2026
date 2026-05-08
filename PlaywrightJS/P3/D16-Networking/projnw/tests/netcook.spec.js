const {test, expect} = require('@playwright/test')

test('API mocking and cookie handling', async ({page}) => {
    page.route("/api/data", route => {
        route.fulfill({
            status:200,
            contentType: 'application/json',
            body: JSON.stringify({messge: 'Hello from mock API!'}),
        });
    });

    await page.goto('http://localhost:3000');

    await page.click('#fetchBtn');

    await expect(page.locator('#result')).toHaveText(/Hello from mock API!/);

    // Click save cookie button
    page.once('dialog', dialog => dialog.accept());
    await page.click('#saveCookieBtn');


    const cookies = await page.context().cookies();
    const sessionCookie = cookies.find(c=>c.name === "session");
    expect(sessionCookie).toBeDefined();
    expect(sessionCookie.value).toBe('abc123');


    await page.context().addCookies([
        {name:'session', value:'fake8-session', domain:'localhost',path:'/'}
    ]);

    //Verify all the cookies
    const allCookies = await page.context().cookies()
    console.log("Cookies:",allCookies);

    // cookies willre reload and restore

    await page.reload();
    expect(await page.evaluate(() => document.cookie)).toContain('session=fake8-session');


});

// npx playwright test tests\netcook.spec.js --headed