//Destructuring
//1.array destructuring
console.log("\n====Array Destructuring====");

let subjects = ["python","javascript","SQL","PHP"];

let [first,second,third]=subjects;

console.log("1st subjevt:",first);
console.log("2nd subject",second);
console.log("3rd subject:",third);

//2.skipping array elements
console.log("\n====skipping array elememts====");

let [subject1, ,subject3] = subjects;

console.log("subject 1:",subject1);
console.log("subject 3:",subject3);

//3.objevt destructuring
console.log("\n====object destructuring====");

let student ={
	name: "Tanvi",
	course: "Bsc IT",
	semester: 6
};

let {name,course,semester} = student;

console.log("Name:",name)
console.log("Course:",course);
console.log("semester:",semester);

//4.renaming variables
console.log("\n====Renaming variables====");

let {name: studentName} = student;
console.log("student name:",studentName);

//5.array spread operator
console.log("\n===Array spread operator====");

let newSubjects = [...subjects, "java"];

console.log("original subjects:",subjects);
console.log("new subjects:",newSubjects);

//6.merging Arrays
console.log("\n====Merging Arrays====");

let programming = ["python","javascript"];
let database = ["mysql","mongoDB"];

let  allskills = [...programming,...database];
console.log("all skills:",allskills);

//7.object spread operator
console.log("\n====Object spread operator====");

let updatedStudent = {
	...student,
	marks: 90,
	city: "Ahmedabad"
};

console.log("Updated Student:",updatedStudent);

//8.rest operator
console.log("\n====Rest Operator====");

function calculateTotal(...marks){
	let total = 0;
	for (let mark of marks){
		total += mark;
	}
	console.log("Total Marks:",total);
}
calculateTotal(85,90,78);
