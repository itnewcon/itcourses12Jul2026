async function getUsers()
{
   try{ 
        const res = await fetch("https://jsonplaceholder.typicode.com/users");
        const data = await res.json();
        console.log(data);
   }catch(err)
   {
    console.error(err);
   }
}

getUsers();



// async function getUsers()  ?  means this function can use the await keyword
// it tells JS "This function will do something asynchronous"
// try{ } catch(err){ .. }  ? error handling, inside try code will be executing, 
//      if an error happens in try, it jumps to catch and shows the error

// await fetch("https://jsonplaceholder.typicode.com/users");\
    // it tells to js  to wait  for this request to finish before moving on
    // res stores the response object

// data = await res.json();
    // .json() converts the response into real usable JS data
    // data =   it holds the actual user data



