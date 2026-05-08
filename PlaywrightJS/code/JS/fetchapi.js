fetch("https://jsonplaceholder.typicode.com/users")
    .then(response => response.json() )     
    .then(data => console.log(data) )  
    .catch(error => console.error("Error:",error) ) 

// .then(response ? it will take response object from fetch -> converts to JSON
// .then(data ? data -> array of objects, json data
// .catch(error ? network error, bad url, it will handle.