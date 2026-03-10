let quotes = [
    "Believe in yourself!",
    "You are stronger than you think.",
    "Every day is a new beginning.",
    "Dream it. Do it.",
    "Small steps make big changes."
];

function generateQuote() {
    let randomIndex = Math.floor(Math.random() * quotes.length);
    let randomColor = "#" + Math.floor(Math.random()*16777215).toString(16);

    document.getElementById("quote").innerText = quotes[randomIndex];
    document.querySelector(".card").style.backgroundColor = randomColor;
}