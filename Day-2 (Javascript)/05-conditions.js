// student grade management system

let studentname = "Tanvi";
let marks = 85;
let attendance = 82;

//1.IF statement
console.log("====IF Statement====");

if(marks >= 40){
	console.log("student has passed.");
}

//2.IF-ELSE statement
console.log("\n====IF-ELSE Statement====");

if(marks >=40 ){
	console.log("Result: PASS");
}else{
	console.log("Result: FAIL");
}

//3.ElSE-IF Ladder
console.log("\n====ELSE-IF Ladder====");

if(marks >= 90){
	console.log("Grade: A+");
}else if(marks >= 80){
	console.log("Grade: A");
}else if(marks >= 70){
	console.log("Grade: B");
}else if(marks >= 60){
	console.log("Grade: C");
}else if(marks >= 40){
	console.log("Grade: D");
}else{
	console.log("Grade: F");
}

//4.nested IF
console.log("\n====NESTED IF====");

if(marks >= 40){
	if(attendance >= 75){
		console.log("Student is eligible for exam.")
	}else{
		console.log("Attendance is below the required limit.");
	}
}else{
	console.log("Student must clear the exam.")
}

//5.Switch Satement
console.log("\n====Switch Statement====");

let semester = 6;

switch(semester){
	case 1:
		console.log("First semester");
		break;
	case 2:
		console.log("Second semester");
		break
	case 3:
		console.log("Third semester");
		break;
	case 4:
		console.log("Fourth semester");
		break;
	case 5:
		console.log("Fifth semester");
		break;
	case 6:
		console.log("Sixth semester");
		break;
	default:
		console.log("Invalid semster");

}

//6.Ternary Operators

console.log("\n====Ternary Operator====");

let result = marks >= 40 ? "PASS" : "FAIL";

console.log("Final Result:",result);

console.log("\nStudent Name:", studentname);
console.log("Marks:",marks);
console.log("Attendance:",attendance);
