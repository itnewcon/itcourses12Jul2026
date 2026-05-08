function pizza(name,  callback)
{
    console.log("Your pizza is ready ", name);
    callback();
}

function callMe()
{
    console.log("Thanks for calling...");
}

pizza("Medium", callMe )

/*
PS C:\vat\StudentsWorkspace\courses\PlaywrightJS\D4-AdvJS\code> node .\callback.js
Your pizza is ready  Medium
Thanks for calling...
*/