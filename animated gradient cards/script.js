let cards = document.querySelectorAll(".card");

cards.forEach(card => {
    card.addEventListener("mouseenter", () => {
        card.style.boxShadow = "0 0 40px rgba(255,255,255,0.9)";
    });

    card.addEventListener("mouseleave", () => {
        card.style.boxShadow = "0 10px 30px rgba(0,0,0,0.3)";
    });
});