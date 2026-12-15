// Functions in js
//1.Function Declaration
console.log("====Function Declaration====");

function displayStudent(){
	console.log("Welcome to javascript programming.");
}
displayStudent();

//2.Function with parameters
console.log("\n====Function with parameters====");

function studentDetails(name,semester){
	console.log("Student Name:",name);
	console.log("Semester:",semester);
}
studentDetails("Tanvi",6);

//3.Function with return value
console.log("\n====Function with return value====");

function calculatePer(obtainMarks,totalMarks){
	return(obtainMarks/totalMarks)*100;
}

let percentage = calculatePer(425,500);

console.log("Percentage:",percentage + "%");


//4.Function for addition
console.log("\n====Addition Function====");

function addition(a,b){
	return a+b;
}
let sum = addition(50,30);

console.log("Addition:",sum);

//5.Function Expression
console.log("\n====Function Expression====");

const calculateArea = function (length,width){
	return length * width;
};

console.log("Rectangle Area :",calculateArea(10,5));


//6.Arrow Function
console.log("\n====Arrow Function====");

const calculateSquare = (number) =>{
	return number * number;
};

console.log("Square:",calculateSquare(5));

//7.Default parameters
console.log("\n====Default parameter====");

function greetStudent(name = "Student"){
	console.log("Hello,",name)
}

greetStudent("Tanvi");
greetStudent();

//8.Multiplication function
console.log("\n====Multiplication Function====");

function multiplicationTable(number){
	for(let i=1;i<=10;i++){
		console.log(number + "X" + i + "=" + (number * i));
	}
}
 
multiplicationTable(6);
