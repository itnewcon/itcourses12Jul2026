const {test, expect} = require('@playwright/test')

test('Select options in HTML dropdown', async({page})=>{
    await page.goto('http://127.0.0.1:5500/D14-AdvEleHandling/dropdown/mdrop.html');
    await page.waitForTimeout(2000);

    await page.selectOption('#colors','blue');
    let selected = await page.$eval('#colors',el => el.value);
    expect(selected).toBe('blue');
    await page.waitForTimeout(2000);


});
