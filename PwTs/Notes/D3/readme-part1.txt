Functions & Arrays (TypeScript for Automation)

Yesterday we learned variables and types.
We move to something very powerful - Functions and Arrays.

In automation we use functions for:
    Login methods
    reusable actions
    utility helpers

And arrays are used for :
    test data
    multiple users
    dynamic inputs


example.ts
    function greet(name:string): string{
        return "hello "+name;
    }

    let myname: string = greet("menuka");
    console.log(myname);

    console.log( greet("Bhavana") )




Explain:
    Function Type variable
    let addnumbers ? declares a variable named addnumbers
    : Type annotation
    (a:number,  b:number) => number               ? Function Type
    1st para   2nd para    fn must return number
    the function is declared but not defined yet.
    function (a,b) ?  anonymous function
    
Example:
    let addnumbers: (a:number,  b:number) => number;
    addnumbers = function (a,b)
    {
        return a+b;
    }
    console.log( addnumbers(10,20) )

    Here we are defining function type separately
    addnumbers will store a function that takes two numbers and returns a number

let area: (r:number) => number;
area = function (r)
{
    return 3.147 * r;
}

console.log( area(10) )
