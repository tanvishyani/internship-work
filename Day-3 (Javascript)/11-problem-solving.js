// Problem solving 
//1.Pallidrome Number
console.log("\n====Palidrome Number====");

let no = 121;
let originalNumber = no;
let reverseNumber = 0;

while(no>0){
	let digit = no % 10;
	reverseNumber = reverseNumber * 10 + digit;
	no = Math.floor(no/10);
}

if(originalNumber == reverseNumber){
	console.log(originalNumber,"is a palidrome number");
}else{
	console.log(originalNumber,"is not a palidrome number")
}

//2.Prime Number
console.log("\n====Prome Number====");

let primeNumber = 17;
let isPrime = true;

if(primeNumber <= 1){
	isPrime = false;
}else{
	for(let i = 2;i<=Math.sqrt(primeNumber);i++){
		if(primeNumber % i === 0){
			isPrime = false;
			break;
		}
	}
}

if(isPrime){
	console.log(primeNumber,"is a prime number");
}else{
	console.log(primenumber,"is not a prime number");
}

//3.Fibonacci Series
console.log("\n====Fibbonacci series====");

let terms = 10;
let firstnumber = 0;
let secondnumber = 1;

console.log("Finnonacci series:");

for(let i=1;i<=terms;i++){
	console.log(firstnumber);

	let nextnumber = firstnumber + secondnumber;
	firstnumber = secondnumber;
	secondnumber = nextnumber;
}
