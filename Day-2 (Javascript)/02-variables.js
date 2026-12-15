// student academic info
//  1. using var
var studentname = "Tanvi";

//  2. using let
let semester = 6;
let marks = 85;

//3. using const
const university = "LJ University";
const totalmarks = 100;

console.log("====Student Academic Details====");

console.log("Student Name:",studentname);
console.log("University:",university);
console.log("Semester:",semester);
console.log("Marks Obtained:",marks);

//calculate percentage
let percentage = (marks / totalmarks)*100;

console.log("Percentage:",percentage + "%");

//updating variables
studentname = "Tanvi Shyani";
semester = 6;
marks = 90;

console.log("\n====Updated Details====");
console.log("Student Name:",studentname);
console.log("Semster:",semester);
console.log("Updated Marks:",marks);

