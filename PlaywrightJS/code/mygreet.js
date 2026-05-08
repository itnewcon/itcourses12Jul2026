function greet(name)
{
    return "Hello,"+name;
}

let x = greet("John");
console.log( x )


function addition( x, y)
{
    let ans = x + y;

    return "Addition is " + ans;
}

let y = addition(5,2);
console.log( y );





function multiplication(num1 , num2 )
{
    let z = num1 * num2;
    return z;
}

console.log("Addition is: "+ multiplication(3,2));
console.log(multiplication(2,4));
console.log("Addition "+multiplication(5,2));


function rectangle(l,w)
{
    // area of rectangle
    return `Area of rectangle ${l} * ${w}  is ${ l*w }`;
}

let ans = rectangle(3,2);
console.log(ans);


/*
write a program division of 2 numbers
division of 10 and 2 is 5 */

let name = prompt("Enter your name: ");
console.log("My name is : "+name);



