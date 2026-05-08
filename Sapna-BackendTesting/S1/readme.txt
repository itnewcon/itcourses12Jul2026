Part 1 – What is Backend Testing?
    Backend Testing means testing the server-side part of an application.

    When you use an app:
        Frontend = What users see
        Backend = What works behind the scenes


    Example:
        When you log into an app:

        Frontend sends username/password
        Backend checks database
        Backend returns success/failure response

    Backend testers verify:
        APIs work correctly
        Database stores correct data
        Server returns proper responses
        Security/authentication works

    Food Delivery App
        Frontend
            Login screen
            Food menu
            Cart page

        Backend
            User authentication
            Order processing
            Payment handling
            Database updates

        Backend testing checks:
            Did API return correct food list?
            Did order save in database?
            Did payment API work?
            Did response return correct status?

                
Part 2 – Frontend vs Backend Testing
    Frontend Testing	Backend Testing
    Tests UI	        Tests APIs
    Buttons	            Server logic
    Colors/layout	    Database
    Browser testing	    Response testing
    Selenium/Playwright	Postman/API tools

Part 3 – Why Backend Testing is Important
    Without backend testing:
        Wrong data may save
        APIs may crash
        Security issues happen
        Payment failures occur
        Mobile/web apps stop working  

    Backend testing ensures:
        Correct data
        Fast response
        Secure APIs
        Stable applications

Part 4 - Client-Server Architecture
    Simple Flow
        Client → Request → Server
        Client ← Response ← Server

    Client
        Browser
        Mobile app
        Frontend application

    Server
        Processes requests
        Accesses database
        Returns response            

    Example

        You open:
            https://example.com/login

        Browser sends:
            POST /login

        Server returns:
            {
                "message": "Login Successful"
            }        


Part 5 – HTTP & HTTPS Basics
    HTTP - 80
        HyperText Transfer Protocol
        Used for communication between:
            Client
            Server

    HTTPS - 443
        Secure version of HTTP

        Uses:
            SSL/TLS encryption
            Secure communication

        Example:
            http://example.com
            https://example.com

        HTTPS is secure.    

Part 6 – Request & Response Lifecycle
    Step-by-Step Flow
        1. User clicks Login
        2. Browser sends request
        3. Server receives request
        4. Database checked
        5. Server creates response
        6. Response sent back
        7. Browser displays result


    Example Request
        POST /login

        Body:
            {
                "username": "admin",
                "password": "1234"
            }        

        Example Response
            {
                "status": "success",
                "token": "abc123"
            }                

Part 7 – REST vs SOAP APIs
    REST API	    SOAP API
    Lightweight	    Heavy
    JSON	        XML
    Faster	        Slower
    Easy to use	    Complex
    Most popular	Enterprise legacy                

    REST API Example
        GET /users

        Response:
            [
                {
                    "id": 1,
                    "name": "John"
                }
            ]

        SOAP Example
            <user>
                <id>1</id>
                <name>John</name>
            </user>    

Part 8 – Monolithic vs Microservices
    Monolithic
        Entire application in one system.

        Example:
            Single application handles:
                - Login
                - Orders
                - Payments            

    Microservices
        Different services work independently.

        Example:
            Login Service
            Order Service
            Payment Service
            Notification Service

        Benefits:
            Easier scaling
            Faster deployment
            Better maintenance       


HANDS-ON PRACTICALS

    Practical 1 – Install VS Code
        Step 1
            Open browser
            Search:
                VS Code download

            Or visit:
                Visual Studio Code

        Step 2
            Download for Windows

        Step 3
            Install with:
                Add to PATH
                Create desktop icon
        
        Step 4
            Open VS Code

Practical 2 – Install Node.js
    Why?
        Needed for backend tools and JavaScript runtime.

    Step 1
    Open:
        Node.js Official Website

    Step 2
        Download LTS version

    Step 3
        Install Node.js

    Step 4 – Verify Installation
        Open terminal:
            > node -v

        Example:
            v22.1.0

        Check npm:
            > npm -v            

Practical 3 – Install Postman
    What is Postman?
        Tool used for API testing.

    Step 1
        Open:
            Postman Official Website

    Step 2
        Download Postman

    Step 3
        Install application

    Step 4
        Open Postman

    Skip sign-in if needed.
    