//scope and hoisting 
//1.Global scope
console.log("\n====Global Scope====");

let university = "LJ University";

function displayUniversity(){
	console.log("University:",university);
}
 displayUniversity();
console.log("Outside Function:",university);

//2.function scope
console.log("\n====Function Scope====");

function studentDetails(){
	let studentName = "Tanvi";
	var course = "Bsc IT";
	console.log("Student Name:",studentName);
	console.log("Course:",course);
}

studentDetails();

//3.Block scope
console.log("\n====Block Scope====");

{
	let semester =6;
	const city = "Ahmedabad";
	var country = "India";

	console.log("semester:",semester);
	console.log("City:",city);
}

console.log("Country :",country);

//4.variable hoisting
console.log("\n====variable hoisting====");
console.log("Value of nu:",number);
var number = 100;
console.log("Updated no :",number);

//5.function hoisting
console.log("\n====Function hoisting====");

greet();

function greet(){
	console.log("Hello, welcome to javascript");
}
//6.let and const scope
console.log("\n====let and const scope====");

if(true){
	let marks = 85;
	const grade = "A";
	console.log("Marks:",marks);
	console.log("Grade:",grade);
}
