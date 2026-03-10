
const input = document.getElementById("textInput");
const used = document.getElementById("used");
const left = document.getElementById("left");

input.addEventListener("input", () => {
    let count = input.value.length;

    used.textContent = count;
    left.textContent = 200 - count;

    if (count > 200) {
        used.classList.add("red");
        left.classList.add("red");
    } else {
        used.classList.remove("red");
        left.classList.remove("red");
    }
});