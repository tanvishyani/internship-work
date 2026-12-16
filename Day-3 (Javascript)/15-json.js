//json
//1.creating a javascript object
console.log("\n====javascript object====");

let student = {
	name: "Tanvi",
	course: "Bsc IT",
	semester: 6,
	university: "LJ University",
	marks: 85
};

console.log("Student object:",student);

//2.converting object into json
console.log("\n====Object to json====");

let joinData = JSON.stringify(student);
console.log("JSON Data:",joinData);

//3.formatting json data
console.log("\n====formatted json====");
let formattedJSON = JSON.stringify(student,null,4);
console.log(formattedJSON);

//4.converting json into object
console.log("\n====JSON to object====");
let convertedObject = JSON.parse(joinData);
console.log("Converted Object:",convertedObject.name);
console.log("Student Name:",convertedObject.course);

//5.accessing json properties
console.log("\n====Accessing Properties====")

console.log("Name:",convertedObject.name);
console.log("Semester:",convertedObject.semester);
console.log("Marks:",convertedObject.marks);

//6.updating object data
console.log("\n====Updating JSON Data====");

convertedObject.marks = 95;
convertedObject.city = "Ahemdabad";

console.log("Updtaed Object:",convertedObject);

//7.Json array
console.log("\n====JSON Array====");

let students = [
	{name: "Tanvi",marks: 85},
	{name: "Mahi",marks:90},
	{name: "Tirth",marks:78}
];

let studentsJSON = JSON.stringify(students);
console.log("Students JSON:",studentsJSON);

//8.Reading JSON Array
console.log("\n====Reading JSON Array====")

let studentList = JSON.parse(studentsJSON);

for(let student of studentList){
	console.log("Name:",student.name);
	console.log("Marks:",student.marks);
}

//9.user input
console.log("\n====User Input====");

const readline = require("readline");

const r1 = readline.createInterface({
	input: process.stdin,
	output: process.stdout
});
r1.question("Enter student name:",function(name){
	let userStudent={
		name: name,
		course: "Bsc IT",
		semester: 6
	};
	let userJSON = JSON.stringify(userStudent);
	console.log("Student JSON Data:",userJSON);
	r1.close();
});
