Page Navigation & Element Interaction

Learning Objectives:
    Open real websites
    Click butons
    Enter text in forms
    Navigate pages
    Use keyboard and mouse actions

Part 1 
    Every website page is treated like an object

    Login Page -> Username -> Password -> Login Button

    We will create seperate files for each page.
    That is called Page Object Model (POM)

    Today we understand Page Actions.

Page Navigation Functions
    goto() -> Open URL
        page.goto("https://www.google.com")

    reload() -> Refresh page
        page.reload()

    back() -> Browser back Button
        page.go_back()

    forward() -> Browser forward Button
        page.go_forward()

    These are basic browser actions

Element Interaction
    click() -> Click button/ link
        page.click("text=Login")
    
    fill() -> Clears + Types text
        page.fill("#username","admin")      <input type="text" id="username" > </input>

    type() -> Type character by character
        page.type("#username","admin")

    clear() -> Clear text field
        page.fill("#username","")


    In real automation -> fill() is mostly used.

Keyboard and Mouse Actions
    Keyboard    
        page.keyboard.press("Enter")
        page.keyboard.press("Tab")

    Mouse
        page.mouse.move(200,200)
        page.mouse.click(200,200)


Hands On Practical
    navigation.py
    
    from playwright.sync_api import sync_playwright

    def navigation_demo():
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()

            page.goto("https://google.com")
            page.wait_for_timeout(2000)

            page.reload()
            page.wait_for_timeout(2000)

            page.goto("https://bing.com")
            page.wait_for_timeout(2000)

            page.go_back()   # google
            page.wait_for_timeout(2000)

            page.go_forward()  # bing
            page.wait_for_timeout(2000)

            browser.close()

    if __name__ == "__main__":
        navigation_demo()


Practical 2 - Login Form Automation
    login.py

        from playwright.sync_api import sync_playwright

        def login_test():
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=False)
                page = browser.new_page()

                # Open login page
                page.goto("https://the-internet.herokuapp.com/login")

                # Fill username
                page.fill("#username", "tomsmith")

                # Fill password
                page.fill("#password", "SuperSecretPassword!")

                # Click login button - <button class="radius" type="submit">Login</button>
                page.click("button[type='submit']")   

                page.wait_for_timeout(4000)

                browser.close()

        if __name__ == "__main__":
            login_test()


    This is REAL automation.
        Browser opened → Data entered → Button clicked → Login done


Practical 3 – Keyboard Actions
    keyboard.py
        from playwright.sync_api import sync_playwright

        def keyboard_demo():
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=False)
                page = browser.new_page()

                page.goto("https://the-internet.herokuapp.com/login")

                page.click("#username")
                page.keyboard.type("tomsmith")

                page.keyboard.press("Tab")
                page.keyboard.type("SuperSecretPassword!")

                page.keyboard.press("Enter")

                page.wait_for_timeout(4000)
                browser.close()

        if __name__ == "__main__":
            keyboard_demo()











