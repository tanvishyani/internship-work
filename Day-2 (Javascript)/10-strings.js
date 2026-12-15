//Strings

//1.String Creation
console.log("\n====String Creation====");

let studentName = "Tanvi";
let course = "Bsc IT";

console.log("Student Name:",studentName);
console.log("Course:",course);

//2.String Length
console.log("\n===String Length===");
let college = "LJ University";

console.log("College Name:",college);
console.log("Length:",college.length);

//3.Accessing Characters
console.log("\n====Accessing Characters====");

console.log("First Char ",studentName[0]);
console.log("Second char:",studentName[1])
console.log("Last Char :",studentName[studentName.length-1]);

//4.Uppercase and Lowercase
console.log("\n====Uppercase andf Lowercase====");

console.log("Uppercase:",studentName.toUpperCase());
console.log("Lowercase:",studentName.toLowerCase());

//5.Slice Method
console.log("\n====Slice Method====");

let subject = "Javascript Programming";

console.log("Original string:",subject);
console.log("Slice (0 ,10:)",subject.slice(0,10));
console.log("Slice (11):",subject.slice(11));

//6.substring mwethod
console.log("\n====Substring method====");

let msg = "I am learning python.python is interesting";

console.log("Original:",msg);
console.log("Replace:",msg.replace("python","javascript"));
console.log("Replace All:",msg.replaceAll("python","javascript"));

//8.Searchimg strings
console.log("\n====Searching Strings====");

let skills = "python,javascript,SQL,PHP";

console.log("Includes Python:",skills.includes("Python"));
console.log("Index of SQL:",skills.indexOf("SQL"));
console.log("Starts with python:",skills.startsWith("Pyhton"));
console.log("Ends with php:",skills.endsWith("PHP"));

//9.Trim Method
console.log("\n====Trim Method====");

let email = "  tanvi@example.com  ";

console.log("Originals:",email);
console.log("After Trim:",email.trim());

//10.Template Literals
console.log("\n===Template Literals===");

let name = "Tanvi";
let semester = 6;

let intro=`My name is ${name} and I am studying in semester ${semester}`;

console.log(intro);

//11.concatenation
console.log("\n====String Concatenation====");

let firstname = "Tanvi";
let lastname = "Shyani";

let fullname = firstname + " " + lastname;

console.log("Full Name:",fullname);

//12.Split Method
console.log("\n====Split Method====");

let programmingLanguage = "python,javascript,java,PHP";

let languageArray = programmingLanguage.split(",");

console.log("Original String:",programmingLanguage);
console.log("Language Array:",languageArray);
