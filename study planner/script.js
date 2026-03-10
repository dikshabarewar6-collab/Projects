let totalTasks = 0;
let completedTasks = 0;

function addTask() {
    const taskInput = document.getElementById("taskInput");
    const priority = document.getElementById("priority").value;
    const taskList = document.getElementById("taskList");

    if (taskInput.value === "") {
        alert("Please enter a task");
        return;
    }

    const li = document.createElement("li");
    li.classList.add(priority);

    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";

    const span = document.createElement("span");
    span.textContent = taskInput.value;

    const deleteBtn = document.createElement("button");
    deleteBtn.textContent = "❌";
    deleteBtn.style.background = "transparent";
    deleteBtn.style.border = "none";
    deleteBtn.style.cursor = "pointer";

    checkbox.addEventListener("change", function () {
        li.classList.toggle("completed");

        if (checkbox.checked) {
            completedTasks++;
        } else {
            completedTasks--;
        }
        updateProgress();
    });

    deleteBtn.addEventListener("click", function () {
        if (checkbox.checked) {
            completedTasks--;
        }
        totalTasks--;
        li.remove();
        updateProgress();
    });

    li.appendChild(checkbox);
    li.appendChild(span);
    li.appendChild(deleteBtn);

    taskList.appendChild(li);

    totalTasks++;
    updateProgress();
    taskInput.value = "";
}

function updateProgress() {
    document.getElementById("progressText").innerText =
        `Completed: ${completedTasks} / ${totalTasks}`;
}