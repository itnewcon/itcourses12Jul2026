Async TS and Error Handling

Browsers take time
APIs take time
Databse calls take time

That is why JavaScript and TypeScript use asynchronous programming.

Today we will understand:

    Promises
    async/await
    Error handling
    Debugging TypeScript
    Real API call using async/await

    This is the backbone of Playwright automation.

Learning Objectives
    Understand Promise
    Understand async/await
    Handle errors using try/catch
    Debug TypeScript code
    Call API using async/await

What is Asynchronous Programming?
    Some operations take time
    We don't block execution
    We handle result later

    Example:
        API request
        Database call
        File read
        Browser action

Promises
    A Promise represents a future value.
    It has 3 states:
        Pending
        Fulfilled
        Rejected    

Promise Example
    function fetchData()
    {
        return new Promise(
            (resolve, reject) => {
                resolve("Data received from server");
            }
        );
    }

    fetchData().then(result => { console.log(result); } )