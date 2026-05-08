let myPromise = new Promise( (resolve, reject)  =>
    {
        setTimeout(  ()=>{ resolve("Task Complete"); } , 5000 );
    }
);

myPromise
    .then( message => {
        console.log(message);
    })
    .catch(
        error => {
            console.log(error);
        }
    );
/*
PS C:\vat\StudentsWorkspace\courses\PlaywrightJS\D4-AdvJS\code> node .\primisetimeout.js
Task Complete
*/