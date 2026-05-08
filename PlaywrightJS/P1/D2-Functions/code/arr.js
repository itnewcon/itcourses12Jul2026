let fruits = ["apple", "banana", "mango" ]
console.log(fruits[0].toUpperCase());  
console.log(fruits[0].toLowerCase());  

fruits.push("Orange");
console.log(fruits);

fruits.pop();
console.log(fruits);

fruits.shift();
console.log(fruits);

fruits.unshift("Apple");
console.log(fruits);

fruits.unshift("Mango");
console.log(fruits.length);   // 3
