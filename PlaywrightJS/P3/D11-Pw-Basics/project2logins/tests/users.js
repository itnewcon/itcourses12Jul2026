const { chromium } = require('playwright');

(
    async ()=> {
        const browser = await chromium.launch({headless:false});

        const user1context = await browser.newContext();
        const user2context = await browser.newContext();

        const user1Page = await user1context.newPage();
        const user2Page = await user2context.newPage();

        user1Page.goto('http://127.0.0.1:5500/D11-Pw-Basics/project2logins/html/mypage1.html');
        user1Page.goto('http://127.0.0.1:5500/D11-Pw-Basics/project2logins/html/mypage2.html');

        await user1Page.fill('#username','sakshi');        
        await user1Page.waitForTimeout(2000);

        await user2Page.fill('#username','niharika');        
        await user2Page.waitForTimeout(5000);

        await browser.close();

    }
)();
