// javascript operators
let marks1 = 85;
let marks2 = 75

// 1.arithmetic operators
console.log("===Arithmetic Operators===");

console.log("Addition:",marks1 + marks2);
console.log("Subtraction:",marks1 - marks2);
console.log("Multiplication:",marks1 * marks2);
console.log("Division:",marks1 / marks2);
console.log("Modules:",marks1 % marks2);
console.log("Exponentiation:",marks1 ** 2);

// 2.assignment operators
console.log("\n===Assignment Operators===");

let totalmarks = 100;
 
totalmarks += 20;
console.log("After += 20:",totalmarks);

totalmarks -=10;
console.log("After -=10:",totalmarks);

totalmarks *= 2;
console.log("After *=2:",totalmarks);

totalmarks /= 2;
console.log("After /=2:",totalmarks);

// 3.comparison operators
console.log("\n===Comparison Operators===");

console.log("85 == '85':",85 == "85");
console.log("85 === '85':",85 === "85");
console.log("85 != 75:", 85 != 75);
console.log("85 !== '85':",85 !== "85");
console.log("85 > 75:",85 > 75);
console.log("85 < 75:",85 < 75);

// 4.logical operators
console.log("\n===Logical Operators===");

let attendance = 85;

console.log("Eligible:",marks1 >= 40 && attendance >= 75);
console.log("Scholarship:",marks1 >= 90 || attendance >= 90);
console.log("Not eligible:",!(marks1 >=40 ));

// 5.increment and decrement
console.log("\n===Increment and Decrement===");
let count = 5;


console.log("Original:",count);
console.log("Increment:",++count);
console.log("Decrement:",--count);

// 6.ternary operator
console.log("\n===Ternary Operator===");

let result = marks1 >= 40 ? "Pass"  : "Fail";

console.log("Result:",result);

// 7.bitwise operator
console.log("\n===Bitwise Operatos===");

console.log("5 & 1:",5 & 1);
console.log("5 | 1:",5 | 1);
console.log("5 ^ 1:",5 ^ 1);
console.log("5 << 1:",5 << 1);
console.log("5 >> 1:",5 >> 1);
