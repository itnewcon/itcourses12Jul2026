function add(a: number, b: number): number {
    return a + b;
}

// create sub, mul, div
/*
    if( b===0 ){
        throw new Error("Can not divide by Zero");
    }
        return a/b;
*/

let num1: number = 20;
let num2: number = 10;

console.log("Number 1:", num1);
console.log("Number 2:", num2);

let ans: number = add(num1,num2) ;
console.log("Addition:", ans);
// console.log("Addition:",  add(num1,num2) );

// write below logic for sub, mul, div
// npx ts-node src\calculator.ts
