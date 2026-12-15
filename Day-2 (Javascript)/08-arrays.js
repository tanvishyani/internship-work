// Arrays 

//1.Array Creation
console.log("====Array Creation====");

let students = ["Tanvi","Mahi","Tirth","Selvi"];

console.log("Students:",students);

//2.adding elements
students[4] = "Devu";
console.log("After Index addition:",students);

//3.Accesing array elements
console.log("\n===Accessing Elememt====");

console.log("First student:",students[0]);
console.log("Second student:",students[1]);
console.log("Last student:",students[students.length - 1]);

//3.Updating array elements
console.log("\n====Updating Elemets====");

students[1] = "Rohan";

console.log("Updated studnets:",students);

//4.Array length
console.log("\n====Array Length====");

console.log("Total Students:",students.length);

//5.push and pop
console.log("\n====Push and Pop====");

students.push("Anju");
console.log("After push :",students);

students.pop();
console.log("After pop:",students);

//6.Unshift and Shift
console.log("\n====Unshift and Shift====");

students.unshift("Karan");
console.log("After unshift:",students);

students.shift();
console.log("After shift:",students);

//7.Slice method
console.log("\n====Slice Method====");

let subjects = ["python","javascript","SQL","PHP","Java"];

let selectedSub=subjects.slice(1,4);

console.log("All subjects :",subjects);
console.log("SElected sub:",selectedSub);

//8.Splice method
console.log("\n====Splice Method====");

subjects.splice(2,1,"React");

console.log("After Splice:",subjects);

//9.Looping through an array
console.log("\n====Looping Through Array====")

for(let i=0;i<subjects.length;i++){
	console.log("Subjects:",subjects[i]);
}

//11.Sorting and reversing
console.log("\n====Sorting and Reversing====");

let marks = [85,65,95,75,90];

marks.sort((a,b)=>a-b);
console.log("Sorted marks:",marks);

marks.reverse();
console.log("Reversed marks:",marks);

//12.Array Filtering
console.log("\n====Filtering Array====");

let passedStudents = marks.filter(mark=>mark>=75);
console.log("Passed Marks:",passedStudents);
