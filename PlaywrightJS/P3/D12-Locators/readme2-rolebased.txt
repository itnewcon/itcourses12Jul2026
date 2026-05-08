Role based locators
        getByRole - 'button', textbox, link, checkbox, radio, heading, img
        
        <input type="submit" value="Login">
        <div role="button">Login</div>

        getByLabel
        getByPlaceholder

        indexrole.html
            <!DOCTYPE html>
            <html>
                <head>
                    <title>Role Based</title>
                </head>
                <body>
                    <h1>Login Page</h1>        

                    <form id="login-form" onsubmit="handleLogin(event)">
                        <label for="email">Email</label>
                        <input id="email" type="email" name="email" />

                        <br><br>

                        <label for="password">Password</label>
                        <input id="password" type="password" name="password" />

                        <br><br>

                        <button type="submit">Login</button>
                    </form>


                    <br>


                    <input type="text" placeholder="Search" aria-label="Search field" />


                    <p id="message"></p>


                    <script>
                        function handleLogin(event) {
                            event.preventDefault();
                            document.getElementById('message').textContent = 'Login successful!';
                        }
                    </script>

                </body>
            </html>

        tests/ login-role.spec.js
                const {test, expect} = require('@playwright/test');

                test.use({headless:false});

                test('', async ({page})=>{
                    await page.goto('');

                    await page.getByLabel('Email').fill('abc@gmail.com');
                    await page.waitForTimeout(2000);

                    await page.getByLabel('Password').fill('abc123');
                    await page.waitForTimeout(2000);

                    await page.getByRole('button',{name:'Login'}).click();
                    await page.waitForTimeout(1000);

                    const msg = page.getByText('Login successful!');
                    await expect(msg).toBeVisible();
                    await page.waitForTimeout(2000);


                    await page.getByPlaceholder('Search').type('Playwright');
                    await page.waitForTimeout(2000);

                });

Here’s a **complete version** of your exercise with a clear **problem statement + full working Playwright test** (perfect for VS Code).

---

# ✅ **Problem Statement**

Create a **Login Page UI** with the following elements and automate it using Playwright:

### 🎯 Requirements:

1. Build a simple HTML login page containing:

   * Email input field
   * Password input field
   * Radio buttons for role selection (**User / Admin**)
   * Checkbox (**Remember Me**)
   * Submit button
   * Search input field (with placeholder)
   * Success message after login

2. Write a Playwright test that:

   * Verifies the page heading
   * Selects **Admin** radio button
   * Checks **Remember Me** checkbox
   * Clicks Login button
   * Verifies success message
   * Uses placeholder to enter text in search box

3. Use Playwright locators:

   * `getByRole`
   * `getByLabel`
   * `getByPlaceholder`

---

# 📄 **index.html (Your UI – small improvement added)**

👉 Added `label association` (important for `getByLabel`)

```html
<!DOCTYPE html>
<html>
<head>
    <title>Role Based</title>
</head>
<body>
    <h1>Login Page</h1>

    <form id="login-form" onsubmit="handleLogin(event)">
        <label for="email">Email</label>
        <input id="email" type="email" name="email" />
        <br><br>

        <label for="password">Password</label>
        <input id="password" type="password" name="password" />
        <br><br>

        <p>Select Role:</p>

        <input type="radio" id="user" name="role" value="user" />
        <label for="user">User</label>

        <input type="radio" id="admin" name="role" value="admin" />
        <label for="admin">Admin</label>

        <br><br>

        <input type="checkbox" id="remember" />
        <label for="remember">Remember Me</label>

        <br><br>

        <button type="submit">Login</button>
    </form>

    <br>

    <input
        type="text"
        placeholder="Search"
        aria-label="Search field"
    />

    <p id="message"></p>

    <script>
        function handleLogin(event) {
            event.preventDefault();
            document.getElementById('message').textContent =
                'Login successful!';
        }
    </script>

</body>
</html>
```

---

# 🧪 **login-role.spec.js (Complete Playwright Test)**

```javascript
import { test, expect } from '@playwright/test';

test('Role based login UI test', async ({ page }) => {

    // Open local HTML file
    await page.goto('file://' + __dirname + '/index.html');

    // 1. Verify heading
    await expect(
        page.getByRole('heading', { name: 'Login Page' })
    ).toBeVisible();

    // 2. Fill using getByLabel
    await page.getByLabel('Email').fill('test@gmail.com');
    await page.getByLabel('Password').fill('123456');

    // 3. Select Admin radio button
    await page.getByRole('radio', { name: 'Admin' }).check();

    // 4. Check Remember Me checkbox
    await page.getByRole('checkbox', { name: 'Remember Me' }).check();

    // 5. Click Login button
    await page.getByRole('button', { name: 'Login' }).click();

    // 6. Verify success message
    await expect(
        page.getByText('Login successful!')
    ).toBeVisible();

    // 7. Use placeholder
    await page.getByPlaceholder('Search').fill('Playwright');

});
```

---

# 🚀 **How to Run in VS Code**

### Step 1: Install Playwright

```bash
npm init -y
npm install -D @playwright/test
npx playwright install
```

### Step 2: Run Test

```bash
npx playwright test
```

---

# 💡 **Important Learning Points**

* `getByRole()` → best for accessibility-based selection
* `getByLabel()` → works only if label is properly linked
* `getByPlaceholder()` → useful for search fields
* `check()` → used for checkbox & radio
* `expect()` → assertions

---

# 🎯 **Bonus Practice (Try Yourself)**

1. Validate **email is required**
2. Select **User role instead of Admin**
3. Uncheck checkbox and verify
4. Assert entered value in search field

---

If you want, I can also:
✅ Add **validation logic (real login)**
✅ Convert this into **automation interview questions**
✅ Add **Playwright + AI version of this test**
