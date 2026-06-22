const prompt = require('prompt-sync')();
let temp = parseFloat(prompt("Enter the temperature:"));
let choice = prompt("Enter CtoF for Celsius to Fahrenheit or FtoC for Fahrenheit to Celsius:");

if (choice === "CtoF") {
    let fahrenheit = (temp * 9/5) + 32;
    console.log(temp + "°C = " + fahrenheit.toFixed(2) + "°F");
}
else if (choice === "FtoC") {
    let celsius = (temp - 32) * 5/9;
    console.log(temp + "°F = " + celsius.toFixed(2) + "°C");
}
else {
    console.log("Invalid choice!");
}