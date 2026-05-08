Hybird UI + API testing - JWT Token-Based Authentication using Local Storage Injection
    TOken based authentication
    Session management
    Using API login for UI testing

Goal:
    Instead of Logging in via UI (typing username/ password )
    We do: Login via API -> get token -> inject into browser -> OPEN UI already logged in

    Log in via API (get token or session)
    Set authenticated session in browser context
    Test UI without logging in manually


Normally:
    we open login page
    enter username/password
    click login

    slow + can fail

Solution: Hybrid testing
    Login using API
    Then test UI (real validation)

In this project:
    we skip login page
    directly give browser a valid token
    open dashboard -> already logged in

1. Token-Based Authentication
    What is token ?
        A token = proof that user is logged in

        header.payload.signature

        inside payload:
            {
                "name":"Hari Prasad",
                "email":"hariprasad@gmail.com"
            }
  
    project/
    │
    ├── tests/
    │   └── hybrid-login.spec.js
    ├── pages/
    │   └── dashboard.html
    ├── utils/
    │   └── auth.js
                Note: convert user data -> JSON, Encode to Base64, Create Fake Token
    ├── playwright.config.js
        

2. API Login
    const token = await loginViaAPI();

    Instead of UI login,
        call function
        get token



Simple Understanding
    
    Normally:
        UI login it is slow

    Hybrid approach:
        API gives token
        Inject token in browser
        Open page
        Already logged in


Prerequisites
    Install Node.js (LTS)

    Install VSCode

    Create Project
        mkdir pw-hybrid
        cd pw-hybrid
        code .

    Open folder in VSCode
        Open Terminal and Run

        npm init -y
        npm install -D @playwright/test
    
    Create Project Structure:
        Inside VS Code, create:
            project/
            ├── tests/
                    hybrid-login.spec.js
            ├── pages/
                    dashboard.html
            ├── utils/
                    auth.js
            ├── playwright.config.js


    package.json
        stores project info
        Tracks dependencies

        This project uses playwright
    
    playwright.config.js
        controls how tests run
        run tests from tests/ folder
        headless: false -> browser opens visually

        module.exports = {
            testDir: './tests',
            use: {
                headless: false
            },
        };


    pages/dashboard.html
        This is your fake application UI
        What is session ?
            session = "User is logged in state"

        what it does:
            const token = localStorage.getItem('auth_token');
            checks: is user logged in ?

        case 1: no token
            if(!token)
                not logged in
                window.location.href="/login.html";
            
        case 2: token exists
            const user = JSON.parse(atob(token.split('.')[1] ))

            Decode token -> extract user info
        
            then:
                document.getElementById('username').innerText = user.name;

                Show user name on screen

        
        This page says:
            “If token exists → show user details
            If not → user is not logged in"    



            pages/dashboard.html
                <!DOCTYPE html>
                <html>
                    <head>
                        <title>Dashboard</title>
                    </head>
                    <body>
                        <h1 id="welcome">Welcome to the Dashboard</h1>
                        <p>User: <span id="username"></span></p>
                        <p>Email: <span id="email"></span></p>

                        <script>
                            const token = localStorage.getItem('auth_token');
                            if (!token) {
                                document.body.innerHTML = "Not logged in!";
                            } else {
                                const user = JSON.parse(atob(token.split('.')[1]));
                                document.getElementById('username').innerText = user.name;
                                document.getElementById('email').innerText = user.email;
                            }
                        </script>
                    </body>
                </html>

    

    utils/auth.js
        This simulates API login
            Fake user data
            Pretends to call API
            Convert user -> encoded string
                const base64Payload = Buffer.from(JSON.stringify(fakeUser)).toString('base64');

            Create fake JWT Token :  const fakeToken = `header.$base64Payload.signature`;
            Instead of real login API, we create a fake login token



            utls/auth.js
                const fakeUser ={
                    name:"Hari Prasad",
                    email:"hariprasad@gmail.com"
                };

                async function loginViaApi(){
                    const base64Payload = Buffer.from(JSON.stringify(fakeUser)).toString('base64');
                    const fakeToken = `header.$base64Payload.signature`;
                    return fakeToken;
                }

                module.exports = {loginViaApi};


        tests/hybrid-login.spec.js

            const { test, expect } = require('@playwright/test');
            const { loginViaApi } = require('../utils/auth');
            const path = require('path');

            test('', async ({page}) => {
                const token = await loginViaApi();

                # Get Toekn, Inject token into browser
                await page.goto('about:blank');
                await page.addInitScript( (token) => {
                    localStorage.setItem('auth_token',token);
                },token);

                # Before page loads? insert token into browser storage
                # user is already logged in

                const fileUrl = 'file://'+path.resolve(__dirname, '../pages/dashboard.html');
                await page.goto(fileURL);

                # Reads token, Extracts user data, Displays name and email

                await expect(page.locator('#username')).toHaveText('Hari Prasad');
                await expect(page.locator('#email')).toHaveText('hariprasad@gmail.com');
            });


Flow:
    Full Flow
        Call API → get token
        Inject token into browser
        Open dashboard
        Validate UI

Run Test:
    npx playwright test

Output:
    Browser Opens
    Dashboard loads
    Username and email displayed
    Test passes


Hybrid Testing means using API for authentication and 
UI for validation to make tests faster and more reliable.

Token-based auth
    store token in localStorage/ cookies
    Used to identify logged-in user

Session management
    Maintain login state using:
        localStorage
        cookies
        sessionStorage

Hybrid approach
    API login + UI validation

Benefits
    Faster (no login steps)
    Stable (less flaky UI)
    reusable


API = Login fast
UI = verify visually
