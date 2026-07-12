HTTP Fundamentals

Part 1 – What is HTTP?
    HTTP stands for:
        HyperText Transfer Protocol

    It is the communication protocol used between:
        Client
        Server        

    Example:
        Browser requests data
        Server sends response

    Real Example

        When you open:
        https://google.com

        Your browser sends:
            GET request

        Google server returns:
            Response with webpage data


    HTTP Request Structure

            A request contains:
                Method
                URL
                Headers
                Body (optional)

            Example:

                POST /login HTTP/1.1
                Host: example.com
                Content-Type: application/json

                {
                "username": "admin",
                "password": "1234"
                }


    HTTP Response Structure
        A response contains:
            Status Code
            Headers
            Response Body

        Example:
            HTTP/1.1 200 OK
            Content-Type: application/json

        Body:
            {
                "message": "Login successful"
            }


Part 2 – HTTP Methods
    HTTP methods define the action to perform.



1. GET Method
    Retrieve data

        Example:
            GET /users

        Response:
            [
            {
                "id": 1,
                "name": "John"
            }
            ]

        Think:
            Read data

2. POST Method
    Create new data

    Example:
        POST /users

    Body:
        {
        "name": "John"
        }

    Think:
        Insert data

3. PUT Method
    Update entire resource

    Example:
        PUT /users/1

    Body:
        {
        "name": "John Updated"
        }
    Think:
        Replace complete data

4. DELETE Method
    Remove data

    Example:
        DELETE /users/1

    Think:
        Delete record

    CRUD Mapping
        Operation	HTTP Method
        Create	    POST
        Read	    GET
        Update	    PUT/PATCH
        Delete	    DELETE

Part 3 – Status Codes
    Status codes tell whether request succeeded or failed.

    2xx – Success
    Code	Meaning
    200	    OK
    201	    Created
    204	    No Content

    Example:
        200 OK

    Means request successful.

3xx – Redirection
    Code	Meaning
    301	    Moved Permanently
    302	    Redirect

    Browser redirected to another URL.

4xx – Client Errors
    Code	Meaning
    400	    Bad Request
    401	    Unauthorized
    403	    Forbidden
    404	    Not Found

5xx – Server Errors
    Code	Meaning
    500	    Internal Server Error
    502	    Bad Gateway
    503	    Service Unavailable

    These indicate backend/server problems.

Practical 1 – Send GET Request
    Step 1
        Open Postman

    Step 2
        Select:
        GET

    Step 3
        Enter URL:
        https://jsonplaceholder.typicode.com/users

    Step 4
        Click:
        Send

    Step 5 – Observe Response
        You will see:

            [
            {
                "id": 1,
                "name": "Leanne Graham"
            }
            ]


Practical 2 – Send POST Request
    Step 1
        Change method:
        POST
    Step 2
        URL:
        https://jsonplaceholder.typicode.com/posts
    Step 3
        Open:
        Body → raw → JSON
    Step 4
        Paste:
        {
        "title": "Backend Testing",
        "body": "Learning APIs",
        "userId": 1
        }
    Step 5
        Click Send

        Expected Response
        {
        "title": "Backend Testing",
        "body": "Learning APIs",
        "userId": 1,
        "id": 101
        }

        