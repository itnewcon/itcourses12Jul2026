fetch("https://jsonplaceholder.typicode.com/users")
    .then(response => response.json() )     // it will take response object from fetch -> converts to JSON
    .then(data => console.log(data) )  // data -> array of objects, json data
    .catch(error => console.error("Error:",error) ) // network error, bad url, it will handle.
