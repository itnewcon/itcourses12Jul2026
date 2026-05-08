API testing

Learn how to write automated tests for APIs [ requesting server for data ]

1. Till now we have learned UI testing using PW
2. But in real companies, testing is not only about UI.
3. We also test APIs (backend services)

Todays topic is:
    API Testing using Playwright

    UI may not be ready
    But APIs are already developed
    So comapanies test APIs first.

    This makes you a complete QA automation Engineer

Learning Objective
    Send API requests using PW
    Validate responses
    Perform CRUD operations (GET, POST, PUT, DELETE)
    Understand how UI and API work together

In PW, we use something called: APIRequestContext
    This helps us to:
        1. Send API calls
        2. Receive responses
        3. Validate data

    So playwright is not only for browser - it is also for backend testing.

Project Structure
    prj/
        tests/
        html/
        package.json
        playwright.config.js -> Project Settings

playwright.config.js
    const { defineConfig } = require('@playwright/test');

    module.exports = defineConfig({
        testDir: './tests',
        retries:1,
        timeout: 30_000,
        workers:3,
        reporter: [['html', { open: 'never' }]],

        use: {
            baseURL: 'https://jsonplaceholder.typicode.com',
            headless: false, // sample fake API
        },

        projects: [
            {
            name: 'Chromium',
            use: { browserName: 'chromium' },
            },
        
        ],

    });

HTML Sample File
    This is optional - but useful to understand how frontend can work with APIs
    Simple Form:
        When user submits form:
            It sends a POST request
            API returns response
            We show alert with ID

        UI -> API -> Response -> UI

        html/dummy-form.html
            <!DOCTYPE html>
            <html>
                <head><title>Dummy Form</title></head>
                <body>
                    <h1>Create Post</h1>
                    <form id="postForm">
                        <input type="text" id="title" placeholder="Title" />
                        <textarea id="body" placeholder="Body"></textarea>
                        <button type="submit">Submit</button>
                    </form>

                    <script>
                        document.getElementById('postForm').addEventListener('submit', async (e) => {
                            e.preventDefault();
                            const title = document.getElementById('title').value;
                            const body = document.getElementById('body').value;


                            const res = await fetch('https://jsonplaceholder.typicode.com/posts', {
                                method: 'POST',
                                headers: { 'Content-Type': 'application/json' },
                                body: JSON.stringify({ title, body, userId: 1 })
                            });


                            const data = await res.json();
                                alert('Post ID: ' + data.id);
                            });
                    </script>
                </body>
            </html>
        

        tests\api.spec.js
            const { test, expect, request } = require('@playwright/test');

            test.describe('API Testing with JSONPlaceholder', () => {
                test('Get https://jsonplaceholder.typicode.com/posts - list of posts' ,
                    async ({request}) =>{
                        const response = await request.get('https://jsonplaceholder.typicode.com/posts');
                
                        expect(response.status()).toBe(200);
                        const posts = await response.json();
                        expect (Array.isArray(posts)).toBeTruthy();
                        expect(posts.length).toBeGreaterThan(0);

                    });

                    test('POST https://jsonplaceholder.typicode.com/posts - create a post', 
                        async ({ request }) => {
                        
                        const newPost = {
                            title: 'Playwright API Test',
                            body: 'Testing API with Playwright',
                            userId: 1
                        };


                        const response = await request.post('https://jsonplaceholder.typicode.com/posts', {
                            data: newPost
                        });

                        expect(response.status()).toBe(201); // Created
                        const resBody = await response.json();
                        expect(resBody.title).toBe(newPost.title);
                        expect(resBody.body).toBe(newPost.body);

                    });



                    test('PUT https://jsonplaceholder.typicode.com/posts/1 - update post', 
                        async ({ request }) => {
                            const updatedPost = {
                                id: 1,
                                title: 'Updated Title',
                                body: 'Updated Body',
                                userId: 1
                            };


                    const response = await request.put('https://jsonplaceholder.typicode.com/posts/1', 
                        {
                            data: updatedPost
                        });


                     expect(response.status()).toBe(200);


                    const body = await response.json();
                    expect(body.title).toBe('Updated Title');
            });


                test('DELETE https://jsonplaceholder.typicode.com/posts/1 - delete post', 
                    async ({ request }) => {
                    const response = await request.delete('https://jsonplaceholder.typicode.com/posts/1');
                    expect(response.status()).toBe(200);
                });









            }
            );

            

    How to Run:
        npx playwright test

    View Report:
        npx playwright show-report


    Add Allure Reports in PW:
        npm install -D allure-playwright

        [install allure commands globally]
        npm install -g allure-commandline --save-dev

        [ update playwright.config.js]
        // Add reporters 
        reporter:[
            ['html',{open:'never'}],
            ['allure-playwright']
        ],
        

    Run Again:
        npx playwright test
        [ this will create a folder allure-results with the raw test data]