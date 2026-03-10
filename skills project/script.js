function pickDecision() {
    let input = document.getElementById("options").value;

    if (input === "") {
        alert("Please enter some options");
        return;
    }

    let choices = input.split(",");
    let randomIndex = Math.floor(Math.random() * choices.length);

    let finalChoice = choices[randomIndex].trim();

    document.getElementById("result").innerText =
        "You should go with: " + finalChoice;
}