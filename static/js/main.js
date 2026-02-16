/* ============================================================
   HealthMate — Main JavaScript File
   Handles UI interactivity, flash animations, and enhancements.
============================================================ */

document.addEventListener("DOMContentLoaded", () => {
    console.log("✅ HealthMate loaded successfully");

    initFlashAutoHide();
    initAnalyzePage();
    initPasswordToggle();
});

/* ------------------------------------------------------------
   ✅ Auto-hide flash messages after delay
------------------------------------------------------------ */
function initFlashAutoHide() {
    const flashes = document.querySelectorAll(".flash");
    if (!flashes.length) return;

    setTimeout(() => {
        flashes.forEach(flash => {
            flash.style.transition = "opacity 0.5s ease";
            flash.style.opacity = "0";

            // Remove completely from layout after fade-out
            setTimeout(() => flash.remove(), 600);
        });
    }, 3000);
}

/* ------------------------------------------------------------
   ✅ Analyze Form — Enhanced Input UX
------------------------------------------------------------ */
function initAnalyzePage() {
    const analyzeForm = document.querySelector(".analyze-form");
    if (!analyzeForm) return;

    console.log("✅ Analyzer form initialized");

    const inputs = analyzeForm.querySelectorAll("input, textarea");

    inputs.forEach(input => {
        input.addEventListener("focus", () => {
            input.style.borderColor = "#4e54c8";
            input.style.transition = "border-color 0.2s ease";
        });

        input.addEventListener("blur", () => {
            input.style.borderColor = "#ddd";
        });
    });
}

/* ------------------------------------------------------------
   ✅ Password Visibility Toggle (Login Forms)
------------------------------------------------------------ */
function initPasswordToggle() {
    const passField = document.querySelector("#password");
    if (!passField) return;

    const toggleBtn = document.createElement("span");
    toggleBtn.textContent = "👁️";
    toggleBtn.style.cursor = "pointer";
    toggleBtn.style.marginLeft = "10px";
    toggleBtn.style.fontSize = "20px";
    toggleBtn.style.userSelect = "none";

    passField.insertAdjacentElement("afterend", toggleBtn);

    toggleBtn.addEventListener("click", () => {
        const isHidden = passField.type === "password";
        passField.type = isHidden ? "text" : "password";

        // Optional: change icon
        toggleBtn.textContent = isHidden ? "🙈" : "👁️";
    });
}

/* ------------------------------------------------------------
   🟦 Future Dashboard Functions (Expandable)
------------------------------------------------------------ */
/*
function initDashboard() {
    console.log("Dashboard initialized");
}

function loadUserStats() {
    console.log("Loading health stats...");
}

function initCharts() {
    console.log("Initializing charts...");
}
*/
