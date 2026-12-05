document.addEventListener("DOMContentLoaded", function () {
    const enquiryForm = document.getElementById("enquiry-form");

    if (enquiryForm) {
        enquiryForm.addEventListener("submit", function () {
            const submitButton = enquiryForm.querySelector(
                'button[type="submit"]'
            );

            if (enquiryForm.checkValidity()) {
                submitButton.disabled = true;
                submitButton.textContent = "Submitting...";
            }
        });
    }
});
// APS Scroll Reveal Animation
const revealSections = document.querySelectorAll(
    ".about, .services, .products, .projects-section, .why-choose, .work-process, .contact"
);

const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
        if (entry.isIntersecting) {
            entry.target.classList.add("visible");
            revealObserver.unobserve(entry.target);
        }
    });
}, {
    threshold: 0.15
});

revealSections.forEach((section) => {
    section.classList.add("reveal");
    revealObserver.observe(section);
});