function updateClock(){
  const now = new Date();
  let h = String(now.getHours()).padStart(2,'0');
  let m = String(now.getMinutes()).padStart(2,'0');
  let s = String(now.getSeconds()).padStart(2,'0');

  document.getElementById("clock").innerText = `${h}:${m}:${s}`;
}

setInterval(updateClock, 1000);
updateClock();

// Theme Toggle
const btn = document.getElementById("themeBtn");

btn.onclick = () => {
  document.body.classList.toggle("day");

  btn.innerText = 
    document.body.classList.contains("day") 
    ? "🌞 Day"
    : "🌙 Night";
};
