// javascript data types

// 1.strings
let studentname = "Tanvi";

// 2.number
let age = 21;
let percentage = 85.5;

// 3.boolean
let isStudent = true;

// 4.undefined
let address;

// 5.null
let phoneNumber = null;

// 6.BigInt
let largenumber = 12345678901234567890n;

// 7.symbol
let uniqueId = Symbol("student");

// 8.object
let student = {
	name : "Tanvi",
	semester : 6,
};

// 9.array
let subjects = ["Javascript","Python","SQL"];

// 10.function
function calculateTotal(a,b){
	return a+b;
};

// display

console.log("====Data Types====");
console.log("String:",studentname, typeof studentname);
console.log("Number:",age, typeof age);
console.log("Percentage:",percentage, typeof percentage);
console.log("Boolean:",isStudent, typeof isStudent);
console.log("Undefined:",address, typeof address);
console.log("Null:",phoneNumber, typeof phoneNumber);
console.log("BigInt:",largenumber, typeof largenumber);
console.log("Symbol:",uniqueId, typeof uniqueId);
console.log("Object:",student, typeof student);
console.log("Array:",subjects, typeof subjects);
console.log("Function:",calculateTotal, typeof calculateTotal);

console.log("Function Result:", calculateTotal(20,30));
