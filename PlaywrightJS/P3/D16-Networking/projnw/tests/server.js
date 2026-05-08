// Setup an Express Server
// Serves static frontend files (HTML,CSS,JS)
// Exposes simple API endpoint at /api/data
// it runs on http://localhost:3000

// imports express library (framework that makes building web servers in node.js )
const express = require('express');  

const path = require('path');

// app ? your server, this one to define routes, middleware, and settings
const app = express();
const PORT = 3000;   // server will listen on http://localhost:3000

// ..  ? one folder up (parent folder)   courses/java
// express.static ? look for it in this directory and serve it directory
// if index.html in a parent folder then it will be loaded automatically 
// http://localhost:3000

app.use(express.static(path.join(__dirname,'..')))

// defines a GET route at /api/data
// http://localhost:3000/api/data
// req ? holds incoming data
// res ? response send back


app.get('/api/data',(req,res) => {
    // sends JSON response to the client
    // {message: 'Hello from real API!'}
    res.json({message: 'Hello to Everyone'});

});

// Starts the server and tells it to listen for requests
app.listen(PORT, () => {
    console.log(`Server running at http://localhost:${PORT}`);
});
 
// node tests\server.js

// Server running at http://localhost:${PORT}
// http://localhost:3000/index.html in your browser