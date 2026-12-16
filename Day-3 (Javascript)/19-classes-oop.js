//classes and oop
//1.creating a class
console.log("\n===Creating a Class====");

class student{
	constructor(name,course,semester){
		this.name = name;
		this.course = course;
		this.semester = semester;
	}
	displayDetails(){
		console.log("Name :",this.name);
		console.log("Course:",this.course);
		console.log("semester:",this.semester);
	}
}

//2.creating an object
console.log("\n===creating an object====");

let student1 = new student("Tanvi","Bsc IT",6);

student1.displayDetails();

//3.constructor
console.log("\n====Contructor====");

let student2 = new student("Mahi","Bsc IT",6);

student2.displayDetails();

//4.inheritance
console.log("\n===inheritance====");

class clgstudent extends student{
	constructor(name,course,semester,university){
		super(name,course,semester);
		this.university = university;
	}
	displayUniversity(){
		console.log("University:",this.university);
	}
}
let student3 = new clgstudent(
	"Tirth",
	"Bsc IT",
	6,
	"LJ University"
);
student3.displayDetails();
student3.displayUniversity();

//5.encapsulation
console.log("\n===Encapsulation====");

class studentmarks{
	#marks;
	constructor(marks){
		this.#marks=marks;
	}
	getMarks(){
		return this.#marks;
	}
	setMarks(newmarks){
		this.#marks=newmarks;
	}
}
let result = new studentmarks(85);
console.log("Original Marks:",result.getMarks());
result.setMarks(95);
console.log("Updated marks:",result.getMarks());
