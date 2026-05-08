Rest API Fundamentals

Learning Objectives 
    Understand what REST API is
    Learn HTTP methods (GET, POST, PUT, DELETE)
    Understand JSON format
    Learn HTTP status codes
    Use Postman
    Test real APIs
    Understand endpoint structure

We are entering the backend communication world.

Till now our apps are static

Now we will connect our app to real data from servers using APIs


Part 2 - What is REST API ?
    REST API = way for apps to communicate with servers using HTTP

    Example:
        Swiggy App
            Request: Get Restaurants
                Server sends data
                    App displays restaurants

    Flutter App -> API -> Server - >REsponse -> APP UI


Part 3 - HTTP Methods
    GET (Read Data)
        Used to fetch data from server

        Get all products 
        Get user profile

    Post (Create data)
        Used to send data to server

        Register user
        Login user

    PUT (Update data)
        Used to update existing data
            Update profile
            Update order

    DELETE (Remove Data)
        Used to delete data
            Delete account
            Remove item from cart

Part 4 - What is JSON ?
    It is the data format used in APIs

    {
        "id":1,
        "name":"Laptop",
        "price":60000
    }


    [
        {
        "id":1,
        "name":"Laptop",
        "price":60000
        },
        {
        "id":2,
        "name":"Mobile",
        "price":20000
        },

    ]

    Key-Value pairs
    Easy to read
    Used in almost all APIs

Part 5 - HTTP Status Codes
    200 - Success
    201 - Created
    400 - Bad Request
    401 - Unauthorized
    404 - Not Found
    500 - Server Error

Part 6 - API Endpoint Structure
    What is ENdpoint ?
        Endpoint = URL of API

        https://jsonplaceholder.typicode.com/posts

        https: -> Protocol
        jsonplaceholder.typicode.com -> server
        posts -> resource

Use Postman to Test API
    Step 1 - Install Postman
        Download and Install:
            Postman

    Step 2 - Open Postman
        Method dropdown (GET, POST)
        URL field
        Send button

    Step 3 - Test GET API
        Enter: https://jsonplaceholder.typicode.com/posts

        Select: GET 
        Click: Send
    
    Step 4 - Observe Response
        JSON data
        Status: 200 OK
        Response time

    This data is exactly what flutter app will receive


    
    Step 5 - Test Single Item
        https://jsonplaceholder.typicode.com/posts/1

    Step 6 - Test POST API
        Change method -> POST
        URL: https://jsonplaceholder.typicode.com/posts
        Body -> raw -> JSON

        {
            "title":"New POST",
            "body":"Learning FLutter API",
            "userId":1
        }

        status: 201 created


    User Login Screen
        POST API call
            Server verfies user
                Returns token
                    App stores token

        
     Test GET:
        https://jsonplaceholder.typicode.com/users
    
    Task 2
        Test POST request

    Task 3
        Find:   
    
    Status Code
    Response time
    JSON structure

INTERVIEW QUESTIONS
    What is REST API?
    What is GET vs POST?
    What is JSON?
    What is status code 404?
    What is endpoint?


1

What does API stand for?
A) Application Programming Interface
B) Advanced Programming Internet
C) App Process Integration
D) None

2

Which method is used to fetch data?
A) POST
B) GET
C) DELETE
D) PUT

3

Which method creates data?
A) GET
B) POST
C) PUT
D) DELETE

4

Which format is commonly used in APIs?
A) XML
B) JSON
C) TXT
D) CSV

5

JSON stands for?
A) Java Source Object Notation
B) JavaScript Object Notation
C) Java System Object Notation
D) None

6

Status code 200 means?
A) Error
B) Success
C) Unauthorized
D) Not Found

7

Status code 404 means?
A) Success
B) Not Found
C) Server Error
D) Unauthorized

8

Which method updates data?
A) POST
B) GET
C) PUT
D) DELETE

9

Which method deletes data?
A) GET
B) POST
C) DELETE
D) PUT

10

What is endpoint?
A) Database
B) API URL
C) Server
D) App

11

Which tool is used for API testing?
A) VS Code
B) Android Studio
C) Postman
D) Chrome

12

Which status code means unauthorized?
A) 200
B) 404
C) 401
D) 500

13

What is JSON key-value pair?
A) "name": "Phone"
B) name=Phone
C) Phone-name
D) None

14

Which method is idempotent?
A) POST
B) PUT
C) DELETE
D) GET

15

Which part is resource in URL?

https://api.com/products

A) https
B) api.com
C) products
D) None

16

Which status code means server error?
A) 200
B) 400
C) 500
D) 201

17

What is request body?
A) Response data
B) Data sent to server
C) URL
D) Header

18

Headers are used for?
A) UI
B) Styling
C) Metadata
D) Animation

19

Which is query parameter?
A) /users
B) ?id=1
C) POST
D) JSON

20

What is REST API based on?
A) HTTP
B) FTP
C) SMTP
D) TCP    











E-commerce)
    https://fakestoreapi.com

Endpoints:

    /products
    /products/1
    /products/categories
    /carts
    /users


ReqRes API (Authentication Practice)
    https://reqres.in

Endpoints:
    /api/users
    /api/users/2
    /api/login
    /api/register


OpenWeather API (Real-world API)
    https://api.openweathermap.org

Example:

    /weather?q=London&appid=YOUR_API_KEY

(need API key)



Task 1 – Basic GET Request
    Use:

    https://jsonplaceholder.typicode.com/posts

    Find total number of posts
    Check status code
    Identify JSON structure

Task 2 – Fetch Single Item
    /posts/1

    Identify fields
    Print title and body

Task 3 – Explore Users API
    /users

    Find:
        Name
        Email
        City

Intermediate Level Tasks
Task 4 – Product API (E-commerce)

    Use:
    https://fakestoreapi.com/products

    Identify:
        Title
        Price
        Category

Task 5 – Search API
    https://dummyjson.com/products/search?q=phone

    Count results
    Identify search keyword usage

Task 6 – Authentication API

    Use:
    https://reqres.in/api/login

    POST Body:
        {
        "email": "eve.holt@reqres.in",
        "password": "cityslicka"
        }

    Check response
    Identify token

Task 7 – Query Parameters
    https://dummyjson.com/products?limit=5

    Understand pagination

Advanced Level Tasks
Task 8 – Weather API

    Use:
    OpenWeather API
        Add API key
        Fetch temperature
        Identify units

Task 9 – Nested JSON
    https://restcountries.com/v3.1/all

    Extract:
        Country name
        Capital
        Flag

Task 10 – Image API
    https://dog.ceo/api/breeds/image/random

    Extract image URL

Task 11 – Error Handling
    Try wrong:
        https://dummyjson.com/invalid

    Observe error

Task 12 – Compare APIs
    Compare:
    FakeStore vs DummyJSON
        Structure
        Fields
        Complexity









MINI ASSIGNMENTS
>Assignment 1 – User Explorer
    Use:
        https://jsonplaceholder.typicode.com/users

    You must:
        * List all users
        * Show:
            Name
            Email
            City

>Assignment 2 – Product Analyzer
    Use:
    https://fakestoreapi.com/products

    -You must:
    * Find:
        Highest price product
        Lowest price product
            * Count total products

>Assignment 3 – Search Feature
    Use:
        https://dummyjson.com/products/search?q=laptop

    -You must:
        * Show search results
        * Count results

>Assignment 4 – Login API Testing
    Use:
        https://reqres.in/api/login

    -You must:
        * Send POST request
        * Capture token
        * Handle error

>Assignment 5 – Country Info App (Concept)
    Use:
        https://restcountries.com/v3.1/all

    -You must:
        * Extract:
            Country
            Capital
            Population

>Assignment 6 – Fun API
    Use:
        https://catfact.ninja/fact

    -You must:
        * Display fact
        * Refresh data

