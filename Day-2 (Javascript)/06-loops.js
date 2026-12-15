// loops

//1.For loop
console.log("===For Loop===");

for(let i = 1; i <= 5; i++){
	console.log("Student Roll number:",i);
}

//2.while loop
console.log("\n====While Loop====");

let count = 1;

while(count <= 5){
	console.log("Count:",count);
	count++;
}

//3.Do-While Loop
console.log("\n====Do-While Loop====");
let semester = 1;

do{
	console.log("Semester:",semester);
	semester++;
}while(semester <= 6);

//4.Nested For Loop
console.log("\n====Nested Loop====");

for(let i=1;i<=3;i++){
	console.log("Class:",i);
	
	for(let j=1;j<=2;j++){
		console.log("Student:",j);
	}
}

//5.Break statement
console.log("\n====Break Statement====");

for(let i=1;i<=10;i++){
	if(i===6){
		break;
	}
	console.log(i);
}

//6.Continue Statement
console.log("\n====Continue Statement====");

for(let i=1;i<=5;i++){
	if(i===3){
		continue;
	}
	console.log(i);
}

//7.Multiplication Table
console.log("\n====Multiplication Table====");

let number = 5;

for(let i=1;i<=10;i++){
	console.log(number + "X" + i + "=" + (number * i));
}
