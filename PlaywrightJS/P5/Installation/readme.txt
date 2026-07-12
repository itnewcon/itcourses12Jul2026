
Step 1 : Install Node.js 
    Download and Install Node.js
    Verify: node -v
            npmv -v

Step 2 : Install VSCode
    Download and Install Code Editor -> VSCode

    Install extensions: 
        • JavaScript
        • Prettier
        • Playwright Test


Step 3 : Install Appium
    Appium is our mobile automation server
    Open terminal and run this command to install Appium globally
        $ npm install -g appium

        Verify: appium -v

        Example:
            PS C:\vat\SW\CO\PlaywrightJS\P5\Installation\prj> appium -v
            3.1.0


Step 4 : Install Appium Driver
    Appium needs a driver to control Android

    Run: 
        $ appium driver install uiautomator2

    This driver helps appium talk to android devices

Step 5 : Install Android Studio
    This is the biggest step.
    Android studio gives us a virtual mobile device

    Google: Download Android Studio
            Download and install
            Open Android Studio
            Start emulator
                Now we create a virtual phone

                Note: Android must be started or launched

                Create Emulator (AVD)
                    Open Android Studio
                    Click More Actions → Virtual Device Manager
                    Click Create Device
                    Choose Pixel 9a
                    Select Android version (ex: Android 13)
                    Click Finish
                    Click play to start emulator

        You now have a virtual android phone

Step 6: Install Android SDK Tools
    Android Studio usuallys installs this automatically

    adb devices

    emulator-5554 device

    perfect-your emulator is connected

    Example:
        PS C:\Users\kccvi\AndroidStudioProjects\SnehaProject> adb devices
        List of devices attached
        emulator-5554   device

Step 7 - Set Environment Variables
    This step helps your system locate android tools

    ANDROID_HOME   C:\Users\<YourName>\AppData\Local\Android\Sdk

    Add to Path:
        %ANDROID_HOME%\platform-tools

    Restart terminal after this step


Step 8: Install Playwright
    Now we install our test framework

    Run:
        npm init playwright@latest
            JavaScript
            Install browsers -> YES

        This installs everything needed for web testing.

Step 9: Install WebDriverIO + Appium Client
    This allows our JavaScript code to talk to Appium

        npm install webdriverio

        npm install appium


Step 10 : Install Appium Chrome Plugin
    This is needed for mobile browser testing.
        appium plugin install --sourc=npm appium-chromedriver

    verify: appium plugin list

You have:
    Node.js
    Appium
    Android Emulator
    Playwright
    VS Code
    

Step 11 : Final Verification Checklist
    before writing code, check everything:
        node -v
        npm -v
        appium -v
        adb devices
