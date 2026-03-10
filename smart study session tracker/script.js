let time = 0;
let interval;
let sessionCount = 0;

const quotes = [
    "Consistency creates success.",
    "Focus today, shine tomorrow.",
    "Learning never stops.",
    "Hard work beats excuses."
];

function startTimer() {
    interval = setInterval(() => {
        time++;
        let minutes = Math.floor(time / 60);
        let seconds = time % 60;

        document.getElementById("timer").innerText =
            minutes + ":" + (seconds < 10 ? "0" : "") + seconds;
    }, 1000);
}

function stopTimer() {
    clearInterval(interval);
    sessionCount++;
    document.getElementById("sessions").innerText = sessionCount;

    let random = Math.floor(Math.random() * quotes.length);
    document.getElementById("quote").innerText = quotes[random];

    time = 0;
    document.getElementById("timer").innerText = "00:00";
}