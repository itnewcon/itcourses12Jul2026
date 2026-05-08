function greet(name: string): string {
  return "Hello " + name;
}

console.log(greet("Vishal"));

let addNumbers: (a: number, b: number) => number;
addNumbers = function (a, b) {
  return a + b;
};

console.log("Addition: "+addNumbers(5, 10));


// Filter : filter data
let scores: number[] = [45, 60, 75, 30, 90];
let passed = scores.filter(score => score >=50 )
console.log("Passed students: ", passed)

// Map : transform data
let prices: number[] = [100, 200, 300];
let discounted = prices.map(price => price * 0.9);
console.log("Dicsounted Prices:",discounted);

// Reduce: combine values
let cart: number[] = [100, 200, 300];
let total = cart.reduce( (sum,item) => sum + item, 0 )
console.log("Total Cart Value: ",total);