We will write very first mobile automation script


mobileTest.js - Tested
    const wdio = require("webdriverio")

    async function runTest(){
        const caps = {
            platformName: "Android",
            "appium:automationName": "UiAutomator2",
            "appium:deviceName": "emulator-5554",
            "appium:browserName": "Chrome",
            "appium:chromedriverAutodownload": true,
        };

        const driver =await wdio.remote({
            protocol: "http",
            hostname: "127.0.0.1",
            port: 4723,
            path: "/",
            capabilities: caps
        });

        await driver.url("https://www.google.com");
        const title = await driver.getTitle();
        console.log("Page title is: ",title);

        await driver.deleteSession();

    }

    runTest().catch(console.error);


Before we run the script, we need to start Appium so that it can
communicate with our emulator

Even though PW is mostly for web automation, you can use it
with WebView or mobile web apps

Install Android Driver
    This installs the Android automation engine that talks to your emulator.
        appium driver install uiautomator2

        Example:
            PS C:\vat\SW\CO\PlaywrightJS\P5\Installation\prj> appium driver install uiautomator2
            ✔ Checking if 'appium-uiautomator2-driver' is compatible
            ✔ Installing 'uiautomator2'
            ℹ Driver uiautomator2@7.1.2 successfully installed
            - automationName: UiAutomator2
            - platformNames: ["Android"]

    Verify Driver Installed
        appium driver list

        Example:
            PS C:\vat\SW\CO\PlaywrightJS\P5\Installation\prj> appium driver list
                ✔ Listing available drivers
                - uiautomator2@7.1.2 [installed (npm)]
                - xcuitest [not installed]
                - espresso [not installed]
                - mac2 [not installed]
                - windows [not installed]
                - safari [not installed]
                - gecko [not installed]
                - chromium [not installed]


    Optional:
        Install Chrome Plugin
            For mobile browser testing:
            appium plugin install --source=npm appium-chromedriver    


    Run:
        Note: instead of just run appium run with secure
            Correct Command - Tested
               $ appium --allow-insecure=uiautomator2:chromedriver_autodownload
            Alternative (Enable for All Drivers)
                appium --allow-insecure=*:chromedriver_autodownload

            The wildcard version is convenient for learning and experimentation.

            [ This may not work ]
                $ appium
                    Appium server started
                    Android driver (UiAutomator2) loaded
                    Ready to accept test commands
                    Plugins not installed → this is fine

        Keep this terminal running
        DO NOT CLOSE IT

    Open another terminal
        PS C:\vat\SW\CO\PlaywrightJS\P5\Installation\prj> adb devices
            List of devices attached
            emulator-5554   device


PS C:\vat\SW\CO\PlaywrightJS\P5\Installation\prj> appium plugin install --source=npm appium-chromedriver


Make sure, in emulator you signed in to playstore and update chrome first
then keep emulator running.

Now Run: 
    PS C:\vat\SW\CO\PlaywrightJS\P5\Installation\prj\tests> node mobileTest.js
        2026-04-24T06:39:05.552Z INFO webdriver: Initiate new session using the WebDriver protocol
        2026-04-24T06:39:05.556Z INFO @wdio/utils: Connecting to existing driver at http://127.0.0.1:4723/
        2026-04-24T06:39:05.582Z INFO webdriver: [POST] http://127.0.0.1:4723/session
        2026-04-24T06:39:56.523Z INFO webdriver: COMMAND navigateTo("https://www.google.com/")
        2026-04-24T06:39:56.553Z INFO webdriver: [POST] http://127.0.0.1:4723/session/bb2d2bf9-0bae-44aa-a250-f4b6d9f3ae8a/url
        2026-04-24T06:39:56.612Z INFO webdriver: DATA {"url":"https://www.google.com/"}
        2026-04-24T06:40:06.412Z INFO webdriver: RESULT null
        2026-04-24T06:40:06.415Z INFO webdriver: COMMAND getTitle()
        2026-04-24T06:40:06.417Z INFO webdriver: [GET] http://127.0.0.1:4723/session/bb2d2bf9-0bae-44aa-a250-f4b6d9f3ae8a/title
        2026-04-24T06:40:06.565Z INFO webdriver: RESULT Google
        Page title is:  Google
        2026-04-24T06:40:06.575Z INFO webdriver: COMMAND deleteSession()
        2026-04-24T06:40:06.586Z INFO webdriver: [DELETE] http://127.0.0.1:4723/session/bb2d2bf9-0bae-44aa-a250-f4b6d9f3ae8a
        2026-04-24T06:40:12.304Z INFO webdriver: RESULT null
    PS C:\vat\SW\CO\PlaywrightJS\P5\Installation\prj\tests> 