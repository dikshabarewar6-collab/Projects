// get input field
let passwordInput = document.getElementById("password");

// get strength text
let strengthText = document.getElementById("strength");

// run function when user types
passwordInput.addEventListener("keyup", checkStrength);

function checkStrength() {

    let password = passwordInput.value;

    // conditions
    let hasUpper = /[A-Z]/.test(password);
    let hasNumber = /[0-9]/.test(password);
    let hasSpecial = /[@#$%^&*!]/.test(password);

    if (password.length < 8) {
        strengthText.innerText = "Strength: Weak ❌";
        strengthText.style.color = "red";
    }
    else if (hasUpper && hasNumber && hasSpecial) {
        strengthText.innerText = "Strength: Strong ✅";
        strengthText.style.color = "green";
    }
    else {
        strengthText.innerText = "Strength: Medium ⚠";
        strengthText.style.color = "orange";
    }
}