function add()
{
    var x = 100;
    console.log(x);
    x=1000;
    console.log(typeof x);
    
    var x = "Hello...";
    console.log(x);
    console.log(typeof x);

}

var x = 100;
var y = 30;

var sum = x + y;
var mul = x * y;

console.log("Addition is "+sum);
console.log("Multiplication is "+mul);

add();
// console.log(x); // ReferenceError: x is not defined
/*
PS C:\vat\StudentsWorkspace\courses\PlaywrightJS\D1-Module1\code> node .\variable.js
100
*/