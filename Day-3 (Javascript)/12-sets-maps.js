//Sets and maps

//1.creating a set
console.log("\n====creating a set====");

let subjects = new Set(["python","javascript","SQL","python"]);

console.log("Subjects:",subjects);
console.log("Set size:",subjects.size);

//2.adding elements
console.log("\n====adding elements====");

subjects.add("PHP");
subjects.add("Java");

console.log("Updated subjects:",subjects);

//3.checking elememts
console.log("\n====checking elements====");

console.log("Has python:",subjects.has("python"));
console.log("Has C++:",subjects.has("C++"));

//4.Deleting elements
console.log("\n====Deleting elements====");

subjects.delete("SQL");
console.log("After deletion:",subjects);

//5.iterating through set
console.log("\n====iterating through set====");

for(let subject of subjects){
	console.log(subject);
}

//6.creating map
console.log("\n====creating a map====");

let student = new Map();

student.set("Name","Tanvi");
student.set("Course","Bsc IT");
student.set("Semester",6);
student.set("University","LJ University");

console.log("Student Details:",student);

//7.accessing map values
console.log("\n====Accessing Map Value====");

console.log("Name:",student.get("Name"));
console.log("Course:",student.get("Course"));
console.log("Semester:",student.get("Semester"));

//8.checking and deleting map values
console.log("\n====checking and deleting map values====");

console.log("Has name:",student.has("Name"));
student.delete("University");
console.log("After Deletion:",student);

//9.iterating through map
console.log("\n====Iterating through map====");

for(let [key,value] of student){
	console.log(key + ":" , value);
}
//10.user input
console.log("\n====user input====");
const readline = require("readline");

const r1 = readline.createInterface({
	input: process.stdin,
	output: process.stdout
});

r1.question("Enter a new subject:",function(subjectName){
	subjects.add(subjectName);
	console.log("Updated subjects:",subjects);
	r1.close();
});
