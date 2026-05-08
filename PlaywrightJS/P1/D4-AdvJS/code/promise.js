let myPromise = new Promise( 
    (resolve, reject) => {
        let success = true;
        if (success) {
                resolve("Order delivered!");
        } else {
                reject("Delivery failed.");
        }
    }
);

myPromise
    .then(response => console.log(response))
    .catch(error => console.log(error))

/*
PS C:\vat\StudentsWorkspace\courses\PlaywrightJS\D4-AdvJS\code> node promise.js
Order delivered!
*/