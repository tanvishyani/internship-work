//date & time
//1.current date and time
console.log("\n====Current date and time====");

let currentDate = new Date();

console.log("Current Date:",currentDate);
console.log("Current Date String:",currentDate.toDateString());
console.log("Current Time:",currentDate.toLocaleTimeString());

//2.getting date deatils
console.log("\n====getting date deatils====");

console.log("Year:",currentDate.getFullYear());
console.log("Month:",currentDate.getMonth()+1);
console.log("Date:",currentDate.getDate());
console.log("Day:",currentDate.getDay());
console.log("Hours:",currentDate.getHours());
console.log("Minutes:",currentDate.getMinutes());
console.log("Seconds:",currentDate.getSeconds());

//3.creating a specific date
console.log("\n====creating a specific date====");

let birthDate = new Date("2005-11-28");
console.log("Birth Date:",birthDate.toDateString());

//4.updating date
console.log("\n====updating date====");

let examDate = new Date();
examDate.setDate(examDate.getDate()+7);
console.log("Date after 7 days:",examDate.toDateString());

//5.Comparing dates
console.log("\n====comparing dates====");

let date1 = new Date("2026-12-15");
let date2 = new Date("2026-12-20");

if(date1 < date2){
	console.log("Date 1 is earlier than date 2");
}else{
	console.log("Date 1 is later than or equal to date 2")
}

//6.date diffrence
console.log("\n====Date Diffrence====");

let startDate = new Date("2026-12-01");
let endDate = new Date("2026-12-15");

let diff = endDate - startDate;
let days = diff / (1000 * 60 * 60 * 24);

console.log("Diffrence in days:",days);
