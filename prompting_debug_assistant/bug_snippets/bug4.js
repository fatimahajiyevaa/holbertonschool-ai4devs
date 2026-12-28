// Bug 4: Loop Error

let i;
let start = 1;
let end = 10;

console.log("Counting Program");
console.log("Starting number:");
console.log(start);

console.log("Numbers:");

for (i = start; i < end; i++) {
    console.log(i);
}

console.log("Counting finished");
console.log("The program should print numbers from 1 to 10");
console.log("But it stops at 9");
