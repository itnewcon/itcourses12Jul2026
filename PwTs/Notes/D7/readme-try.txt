When API or browser fails, we must handle errors.



function riskyOperation()
{
    try{
        throw new Error("Something went wrong!");
    }catch(error)
    {
        console.log("Error caught:", (error as Error).message );     
        // error as Error ? treats error as unknown type so we cast it to ERROR
    }
}

riskyOperation();


Custom Error

class LoginError extends Error {
    constructor(message: string){
        super(message);
        this.name = "LoginError";
    }
}

function login(username: string)
{
    if(username !== "admin" )
    {
        try{
            throw new LoginError("Invalid User")
        }catch(error)
        {
            console.log("Custom Error:", (error as Error).message )
        }
    }else{
        console.log("Welcome Admin");
    }
}

login("guest")

Hands on - Real API Call using async/await

https://jsonplaceholder.typicode.com/posts/1


async function getPost()
{
    try{
        const response = await fetch("https://jsonplaceholder.typicode.com/posts/1");

        if(!response.ok)
        {
            throw new Error("Failed to fetch Data")
        }

        const data = await response.json();   // convert response to JSON,  await ? conversion may take time
        console.log("Post Title:",data.title);
        console.log("Post Body:",data.body);

    }catch(error)
    {
        console.log("API Error:", (error as Error).message );
    }

}
getPost();



What Just Happened?

    ✔ We called API
    ✔ Waited using await
    ✔ Checked response
    ✔ Converted to JSON
    ✔ Handled errors safely

Real Automation Use Case

    Async is used for:

    ✔ API testing
    ✔ Waiting for element
    ✔ File uploads
    ✔ Database calls
    ✔ Authentication token generation

    Today you understood the heart of automation — asynchronous programming.
    Every Playwright action, every API call, every browser step uses async/await.
    Master this, and you master automation.