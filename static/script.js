const form = document.querySelector(".glass-form");
const preview = document.getElementById("preview");

form.addEventListener("submit", (e) => {
    e.preventDefault();
    
    // Get values from the form
    const phdStatus = form.phd.value; // Should be "Yes" or "No"
    const exp = parseInt(form.experience.value);
    const pubs = parseInt(form.publications.value);
    const p_granted = parseInt(form.patents_granted.value);

    let isEligible = false;

    // Matching the Superstar Logic from generate_data.py
    if (phdStatus === "Yes") {
        if (exp >= 5 && pubs >= 5) isEligible = true;
        else if (exp >= 2 && (pubs >= 12 || p_granted >= 1)) isEligible = true;
    }

    // UI Feedback
    if (isEligible) {
        preview.innerText = "AI Prediction: Likely Eligible! Analyzing patterns...";
        preview.style.color = "#2ecc71";
    } else {
        preview.innerText = "AI Prediction: Criteria not met. Analyzing details...";
        preview.style.color = "#ff4d4d";
    }

    setTimeout(() => { form.submit(); }, 1500);
});