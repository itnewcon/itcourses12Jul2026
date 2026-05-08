Day 1 – Introduction to APIs

What is an API?
    API stands for Application Programming Interface.
        Think of an API as a waiter in a restaurant:
            You (client) place an order.
            The waiter (API) takes the request.
            The kitchen (server) prepares the food.
            The waiter delivers the response back to you.

        In software, an API allows two applications to communicate with each other.

    Example
        When you use a weather app:
            The app sends a request to the weather server.  
            The server returns today's weather data.
            The app displays it.

        Without APIs, modern applications would be isolated islands  

Why APIs Are Important ?
    APIs are everywhere.

    Benefits
        Enable communication between systems
        Allow data sharing
        Speed up development
        Support automation
        Power mobile and web applications
        Enable third-party integrations

    Uses ?
        Payment gateways
        Login with Google
        Social media sharing
        Weather applications
        E-commerce platforms

    
    If the internet were a city, APIs would be its roads.

    API vs Web Service
    Feature	                API	                Web Service
    Communication	        Any protocol	    HTTP mainly
    Internet Required	    Not always	        Usually yes
    Format	                JSON, XML, etc.	    XML, JSON
    Scope	                Broader	            Subset of API


    Every Web Service is an API.
    Not every API is a Web Service.


Types of APIs
    1. REST API
       REST stands for Representational State Transfer.
            Features:
                Uses HTTP methods
                Lightweight
                Mostly uses JSON
                Most widely used

            Example: 
                GET /users/1 

    2. SOAP API
        SOAP stands for Simple Object Access Protocol.
        Features:
            Uses XML only
            Strict standards
            More secure
            Common in enterprise systems

            <soap:Envelope>
                <soap:Body>
                    <GetUser/>
                </soap:Body>
            </soap:Envelope>            

    3. GraphQL
            Developed by Meta.

            Features:
                Request exactly what you need
                Reduces over-fetching
                Single endpoint

            Example:

                {
                    user(id: 1) {
                        name
                        email
                    }
                }

    API Examples
        Google Maps API
        PayPal API
        OpenWeather API
        Stripe API
        X API

Part 2: Hands-On
    Step 1: Install Postman    
        Download and install Postman from its official website.
        After installation:
            Launch the application
            Sign in (optional but recommended)


    Step 2: Explore Postman Interface
        Main sections:
            Sidebar (Collections, History)
            Request Builder
            URL Bar
            Method Dropdown
            Response Panel

        Spend a few minutes clicking around. Nothing explodes.

        Step 3: Send Your First GET Request

            We'll use a free testing API.

            Endpoint
                https://jsonplaceholder.typicode.com/posts/1
            Steps
                Open Postman
                Click New Request
                Select method as GET
                Enter the URL
                Click Send
            Expected Response
            {
                "userId": 1,
                "id": 1,
                "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit",
                "body": "quia et suscipit..."
            }

    Understanding Request and Response
        Request Components
            Method: GET
            URL
            Headers
            Body (not used in GET)

        Response Components
            Status Code: 200 OK
            Response Body
            Headers
            Response Time


        Practice Exercise
            Try these endpoints:
                https://jsonplaceholder.typicode.com/users/1
                https://jsonplaceholder.typicode.com/todos/1
                https://jsonplaceholder.typicode.com/comments/1

            Observe:
                Different JSON structures
                Different data returned                


    Mini Assignment

        Perform a GET request for:
            https://jsonplaceholder.typicode.com/albums/1

        Answer these questions:
            What is the status code?
            What is the album title?
            What is the userId?    


Key Takeaways
    APIs enable software communication.
    REST is the most commonly used API style.
    Postman is the industry's favorite API testing tool.
    A GET request retrieves data from a server.

Interview Questions
    What does API stand for?
    Explain REST API.
    Difference between API and Web Service.
    What are common API types?
    Why is Postman used?

Homework
    Install Postman.
    Test 5 public GET APIs.
    Note down status codes and responses.
    Identify whether they are REST APIs.


What does API stand for?

A) Application Program Integration
B) Application Programming Interface
C) Automated Programming Interface
D) Application Process Interface

What is the primary purpose of an API?

A) To design user interfaces
B) To allow communication between software applications
C) To store data permanently
D) To create databases

Which of the following best describes an API?

A) A programming language
B) A communication bridge between applications
C) A database server
D) An operating system

Which API type is most commonly used in modern web applications?

A) SOAP
B) REST
C) FTP
D) SMTP

REST APIs typically use which data format?

A) XML only
B) JSON primarily
C) CSV only
D) Plain text only

SOAP stands for:

A) Simple Object Access Protocol
B) Structured Object Access Program
C) Server Object Access Protocol
D) Simple Online Access Process

Which API style allows clients to request exactly the data they need?

A) REST
B) SOAP
C) GraphQL
D) XML-RPC

GraphQL was originally developed by:

A) Google
B) Microsoft
C) Meta
D) Amazon

Which of the following is true?

A) Every API is a Web Service
B) Every Web Service is an API
C) APIs and Web Services are completely unrelated
D) REST is not an API

Which tool is widely used for manual API testing?

A) Eclipse
B) MySQL
C) Postman
D) Jenkins

Which HTTP method is used to retrieve data?

A) POST
B) DELETE
C) GET
D) PUT

Which company provides the JSONPlaceholder test API?

A) Microsoft
B) It is a free public fake API service
C) Google
D) Oracle

Which of the following is a real-world API example?

A) Google Maps API
B) MS Paint
C) Notepad
D) Calculator

In the restaurant analogy, the waiter represents:

A) Database
B) API
C) Server
D) Browser

What is the response status code for a successful GET request?

A) 404
B) 500
C) 200
D) 301

Answers
B
B
B
B
B
A
C
C
B
C
C
B
A
B
C

