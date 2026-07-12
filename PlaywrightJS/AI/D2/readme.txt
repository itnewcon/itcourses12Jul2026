Debugging and API Testing with Postman

Debugging applications and testing APIs.


Have you ever clicked a button and nothing happened?
Have you ever seen a website showing 'Something went wrong'?

As testers and developers, our job is to investigate why

Today, we will learn how to inspect websites using browser developer tools 
and how to test APIs using Postman.

Part 1: Browser Developer Tools
    Modern browsers provide powerful tools for developers and testers.

    These tools help us inspect web pages, investigate errors, monitor API calls, 
    debug JavaScript, and analyze performance.

    You can open Developer Tools by pressing:

        F12

        or

        Right Click → Inspect


    The Elements tab allows us to inspect and modify HTML and CSS.

    Everything you see on the page is represented as HTML.

What Testers Use Elements For
    Identifying locators
    Understanding page structure
    Verifying hidden fields
    Investigating UI issues
    Supporting automation engineers


    Change: Login
    To: Welcome Students


    Console Tab:
        The console like doctors report for a website
        JS errors appear in console tab

        Uncaught TypeError
        ReferenceError
        Failed to load resources
        Type Error



GET  URL ENDPOINT

Show all products.   -      GET /products   200 OK
Create new information -    POST /users     201 Created
Put updates existing info -  PUT  /users/10  400 Bad Request
Delete removes information - DELETE  /cart/5  401 Unauthorized

404 not Found
500 internal server error






