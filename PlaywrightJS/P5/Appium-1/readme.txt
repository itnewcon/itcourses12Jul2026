Appium Core Concepts
    What is Appium ?
        Appium is an open-source mobile automation tool.

    It allows us to automate
        Android apps
        iOS apps
        Mobile browsers

    The best part? we can use JS and tool like WebdriveIO to write our tests.

Appium Architecture
    How appium works internally

    Whenever you run a test, this is what happens ?
        Your test script (JS Code)
        WebdriverIO (Client)
        Appium Server
        Driver (UiAutometer2)
        Android Emulator / Real Device


    Your script sends commands like: open browser
    WebdriverIO converts it into HTTP requests
    Appium server receives those requests - it should be running in one terminal
    Appium sends them to the Android driver (UiAutomator2)
    The driver Performs actions on the device

    So, appium is baiscally a middleman between your code and the device

Part 3: Desired Capabilities
    Now lets talk about Capabilities - this is how we tell appium what to do ?
    THink of it like configuration settings before starting a test.


    const caps = {
        platformName: "Android",
        "appium:automationName": "UiAutomator2",
        "appium:deviceName": "emulator-5554",
        "appium:browserName": "Chrome"
    };

        platformName → Which OS → Android
        automationName → Engine → UiAutomator2
        deviceName → Emulator or real device
        browserName → Chrome browser

    
Part 4: WebDriver Protocol
    Now comes a slightly technical but very important concept - WebDriver Protocol.

    This is the language used between your code and Appium

    When you write this:
        await driver.url("https://www.google.com");

        it actually becomes an HTTP requests

        POST /session/123/url
        {
            "url":"https://www.google.com"
        }

        Appium receives it -> Executes it -> sends response back.

    Remember:
        Your code → HTTP request → Appium → Device

Part 5: Live Demo
    When we run the test:
        Appium starts the server
        WebdriverIO connected to it
        Emulator opened Chrome
        Google loaded
        Title printed

    What is the role of Appium Server? Middlelayer            

    Appium = automation server
    Architecture = Script → Server → Driver → Device
    Desired Capabilities = setup configuration
    WebDriver Protocol = communication language