// Dark / Light Mode Toggle
let toggleBtn = document.getElementById("toggleBtn");

toggleBtn.addEventListener("click", () => {
    document.body.classList.toggle("dark");
});

// Random Color Generator
let colorBtn = document.getElementById("colorBtn");
let codeText = document.getElementById("code");

colorBtn.addEventListener("click", () => {
    let randomColor = "#" + Math.floor(Math.random() * 16777215).toString(16);
    
    document.body.style.background = randomColor;
    codeText.textContent = randomColor;
});