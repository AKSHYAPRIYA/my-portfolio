
// ==========================================
// PORTFOLIO - STATIC JAVASCRIPT
// No Backend API Required
// ==========================================

// Current Year
document.getElementById("year").textContent = new Date().getFullYear();


// Mobile Navigation
function toggleMenu() {
    document.querySelector(".nav-links").classList.toggle("show");
}

document.querySelectorAll(".nav-links a").forEach(link => {
    link.addEventListener("click", () => {
        document.querySelector(".nav-links").classList.remove("show");
    });
});


// Create Portfolio Card
function createCard(title, details = [], links = []) {
    return `
        <div class="info-card">
            <h3>${title}</h3>

            ${details.filter(Boolean).map(item =>
                `<p>${item}</p>`
            ).join("")}

            <div class="card-links">
                ${links.map(link =>
                    `<a href="${link.url}"
                        target="_blank"
                        rel="noopener noreferrer">
                        ${link.label}
                    </a>`
                ).join(" ")}
            </div>
        </div>
    `;
}


// ==========================================
// SKILLS
// ==========================================

const skills = [
    ["Python", "Programming"],
    ["Java", "Programming"],
    ["HTML", "Web Development"],
    ["CSS", "Web Development"],
    ["JavaScript", "Web Development"],
    ["MySQL", "Database"],
    ["SQLite", "Database"],
    ["Flask", "Backend Development"],
    ["Cloud Computing", "Cloud Technology"],
    ["Machine Learning", "Artificial Intelligence"],
    ["Agentic AI", "Artificial Intelligence"],
    ["Git", "Version Control"],
    ["GitHub", "Version Control"],
    ["VS Code", "Development Tool"]
];

document.getElementById("skills-list").innerHTML =
    skills.map(skill =>
        createCard(skill[0], [skill[1]])
    ).join("");


// ==========================================
// EDUCATION
// ==========================================

const education = [
    {
        degree: "Master of Computer Applications (MCA)",
        institution: "Pondicherry University - Karaikal Campus",
        year: "2027 (Expected)"
    },
    {
        degree: "B.Sc. Computer Science",
        institution: "Avvaiyar Government College for Women, Karaikal",
        year: "2025"
    }
];

document.getElementById("education-list").innerHTML =
    education.map(item =>
        createCard(item.degree, [
            item.institution,
            item.year
        ])
    ).join("");


// ==========================================
// PROJECTS
// ==========================================

const projects = [
    {
        title: "CloudNest",
        description: "A Cloud-Based Productivity Platform with Agentic AI. A centralized cloud workspace that brings multiple productivity tools together and uses Agentic AI to perform user-requested tasks.",
        technologies: "Python, Flask, SQLite, AI, Cloud Computing"
    },
    {
        title: "Customer Churn Prediction",
        description: "A Machine Learning project focused on analysing customer data and predicting customers who may stop using a service.",
        technologies: "Python, Machine Learning"
    }
];

document.getElementById("projects-list").innerHTML =
    projects.map(item =>
        createCard(item.title, [
            item.description,
            "Technologies: " + item.technologies
        ])
    ).join("");


// ==========================================
// CERTIFICATIONS
// ==========================================

const certifications = [
    "JavaScript Fundamentals",
    "Crash Course in Artificial Intelligence",
    "Ethical Hacker",
    "Introduction to Cybersecurity",
    "Networking Basics",
    "Introduction to Cybersecurity Awareness",
    "Introduction to Image Generation with Google Cloud"
];

document.getElementById("certifications-list").innerHTML =
    certifications.map(item =>
        createCard(item, ["Professional Certification"])
    ).join("");


// ==========================================
// EXPERIENCE
// ==========================================

// Hide Experience section because no experience
// details are currently being displayed.

document.getElementById("experience")?.remove();


// ==========================================
// CONTACT
// ==========================================

// Contact is handled directly through HTML mailto:
// and tel: links. No form or backend required.

console.log("Portfolio loaded successfully!");
