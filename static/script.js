const steps = document.querySelectorAll(".form-step");
const nextButtons = document.querySelectorAll(".next-btn");
const ansSelect = document.querySelector('select[name="ans"]');
const reasonField = document.querySelector('textarea[name="reason"]');
const progress = document.querySelector(".progress");

let currentStep = 0;

// Show first step
steps[currentStep].classList.add("active");

// Update progress bar
function updateProgress() {
    const percent = ((currentStep) / (steps.length - 1)) * 100;
    progress.style.width = percent + "%";
}

// Initial progress
updateProgress();

// Update reason field
function updateReasonField() {
    if (ansSelect.value === "No") {
        reasonField.disabled = false;
        reasonField.style.backgroundColor = "white";
    } else {
        reasonField.disabled = true;
        reasonField.value = "";
        reasonField.style.backgroundColor = "#f0f0f0";
    }
}

// Initial check
updateReasonField();

// Listen to change
ansSelect.addEventListener("change", updateReasonField);

// Next buttons
nextButtons.forEach(button => {
    button.addEventListener("click", () => {
        const inputs = steps[currentStep].querySelectorAll("input, select, textarea");

        for (let input of inputs) {
            if (!input.checkValidity()) {
                input.reportValidity();
                return;
            }
        }

        steps[currentStep].classList.remove("active");
        currentStep++;
        steps[currentStep].classList.add("active");

        updateProgress();
    });
});
