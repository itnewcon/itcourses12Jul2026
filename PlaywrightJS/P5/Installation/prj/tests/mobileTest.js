const wdio = require("webdriverio")
/*
    require() is used to import a module in Node.js
    we are importing the webdriverio library
    imported module is stored in the variable wdio
    this helps us automate browsers and mobile applications

*/

/*
    async ? allows us to use await inside the function
    since automation commands take time, asynchronous programming is necessary


*/
async function runTest(){

    /*
        Creates an object called caps.
        caps stands for Desired Capabilities
        These tell Appium what type of device and application to automate

    */
    const caps = {
        platformName: "Android",    
        // Specifies the mobile OS, automating an ANdroid Device
        "appium:automationName": "UiAutomator2",
        // which automation engine to use, UiAutomator2 recommended for Android

        "appium:deviceName": "emulator-5554",
        // specifies the device name, emulator-5554, first android emulator

        "appium:browserName": "Chrome",
        // we want to automate the Chrome browser

        "appium:chromedriverAutodownload": true,
        // automatically downloads the correct ChromeDriver version
        // when emulators chrome version changes, save manual setup effort
    };

    // Create a new WebDriver session
    // Connects WebDriverIO to the Appium server
    // await ? ensures the connection completes before proceeding
    const driver =await wdio.remote({
        protocol: "http",    // communication protocol, appium runs on HTTP
        hostname: "127.0.0.1", // means localhost, appium server is running on your system
        port: 4723,  // default Appium server port, WebDriverIO will connect to this port
        path: "/",  // server endpoint path, /
        capabilities: caps  // passes the capabilities object we created earlier
    });

    await driver.url("https://www.google.com");
    // Opens Google in the mobile Chrome browser

    const title = await driver.getTitle();
    // fetces the current page title
    // title holds value "Google"

    console.log("Page title is: ",title);
    // prints page title in the terminal

    await driver.deleteSession();
    // closes the browser session
    // ends communication with Appium
    // always important for cleanup

}


// calls the function, if any error occurs, it will be printed to the console
runTest().catch(console.error);

// node mobileTest.js
/*
This program:
    Connects to an Android emulator
    Launches Chrome
    Opens Google
    Retrieves the page title
    Prints it
    Closes the session
*/
/* Exeuction Flow
    1. Import WebdriverIO
    2. Define capabilities
    3. Connect to Appium
    4. Launch Chrome on Android
    5. Open Google
    6. Get page title
    7. Print title
    8. Close session

Use:
    Mobile web automation
    Cross-browser testing
    Smoke testing
    Regression testing
    Appium practice

Note: A tiny script, but it's doing a lot of heavy lifting behind the scenes.
*/