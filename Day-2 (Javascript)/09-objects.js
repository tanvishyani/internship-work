//objects

//1.Object creation
console.log("\n====Object Creation====");

let student={
	name : "Tanvi",
	course : "Bsc IT",
	semester : 6,
	university : "LJ University",
	marks : 85
};

console.log("Student Details:",student);

//2.Accessing object
console.log("\n====Accessing Objects====");

console.log("Name:",student.name);
console.log("Course:",student.course);
console.log("Semester:",student.semester);
console.log("Marks:",student.marks);

//3.Updating object properties
console.log("\n====Updating Objects====");

student.marks = 90;
student.semester = 7;

console.log("Updated Marks:",student.marks);
console.log("Updated Semester:",student.semester);

//4.Adding new properties
console.log("\n====Adding New properties====");

student.city = "Ahmedabad";
student.skills = ["Python","Javascript","SQL"];

console.log("Updated student object:",student);

//5.Deleting object properties
console.log("\n====Deleting Properties====");

delete student.city;

console.log("After deletion:",student);

//6.Object Methods
console.log("\n====Object Method====");
 let employee = {
	name : "Mahi",
	department : "IT",
	salary : 20000,

	displayDetails: function(){
		console.log("Emloyee name :",this.name);
		console.log("Department :",this.department);
		console.log("Salary :",this.salary)
	}
};

employee.displayDetails();

//7.Nested Objects
console.log("\n====Nested Objects====");

let college = {
	clgName : "LJ University",
	location : "Ahmedabad",
	department:{
		name : "IT",
		semester : 6
	}
};

console.log("College:",college.clgName);
console.log("Location:",college.location);
console.log("Department:",college.department.name);
console.log("Semester:",college.department.semester);

//8.Object keys,values and entries
console.log("\n====Object keys.values and entries====");

console.log("keys:",Object.keys(student));
console.log("Values:",Object.values(student));
console.log("Entries:",Object.entries(student));

//9.checking object properties
console.log("\n====Checking properties====");

console.log("Has name:",student.hasOwnProperty("name"));
console.log("Has email:",student.hasOwnProperty("email"));

//10.Looping through an object
console.log("\n====Loopinh through object====");

for(let key in student){
	console.log(key + ":", student[key]);
};
