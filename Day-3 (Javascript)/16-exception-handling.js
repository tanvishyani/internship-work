//Exception handling 
//1.Try and catch
console.log("\n====Try and catch====");

try{
	let result = 10/0;
	console.log("Result:",result);
	let number = undefined;
	console.log(number.toUpperCase());
}catch(error){
	console.log("Error:",error.message);
}

//2.finally block
console.log("\n====Finally Block====");

try{
	console.log("Program is running...");
}catch(error){
	console.log("something went wrong:",error.message);
}finally{
	console.log("Finally block executed.");
}
//3.Throw statement
console.log("\n====Throw Statement====");

let age = 16;

try{
	if(age<18){
		throw new Error("You are not eligible to vote.");
	}
	console.log("You are eligible to vote.")
}catch(error){
	console.log("Error:",error.message);
}
//4.handling JSON error
console.log("\n====JSON Error Handling====");

try{
	let data = JSON.parse(`{"name":"Tanvi"}`);
	console.log("Student Name:",data.name);
}catch(error){
	console.log("Invalid JSON:",error.message);
}
