//Math object
//1.Basic math operation
console.log("\n====basic math operations====");

let no = 25.75;

console.log("Original Number:",no);
console.log("Square Root:",Math.sqrt(no));
console.log("Power:",Math.pow(5,2));
console.log("Absolute Value:",Math.abs(-25));

//2.Rounding methods
console.log("\n====Rounding Methods====");

let value = 8.6;
console.log("Round:",Math.round(value));
console.log("Floor:",Math.floor(value));
console.log("Ceil:",Math.ceil(value));
console.log("Trunc:",Math.trunc(value));

//3.Maximum and minimum
console.log("\n====Maximum and Minimum====");

let marks = [75,85,90,65,95];

console.log("Marks:",marks);
console.log("Maximum Marks:",Math.max(...marks));
console.log("Minimum Marks:",Math.min(...marks));

//4.Random numbers
console.log("\n====Random Numbers====");

console.log("Random Number:",Math.random());
console.log("Random Number(1-10):",Math.floor(Math.random()*10)+1);

//5.other math methods
console.log("\n====Other math methods====");

console.log("Cube Root:",Math.cbrt(27));
console.log("Sign:",Math.sign(-10));
console.log("PI Value:",Math.PI);

//6.user input
console.log("\n====User Input====");

const readline = require("readline");

const r1 = readline.createInterface({
	input: process.stdin,
	output: process.stdout
});

r1.question("Enter a number:",function(input){
	let userno = Number(input);
	if(input.trim() === "" || !Number.isFinite(userno)){
		console.log("Please enter a valid number.");
	}else{
		console.log("Square Root:",Math.sqrt(userno));
		console.log("Square:",Math.pow(userno,2));
		console.log("Rounded Value:",Math.round(userno));
		console.log("Absolute Value:",Math.abs(userno));
	}
	r1.close();
});
