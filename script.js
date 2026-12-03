
const API = "https://my-portfolio-backend-cmc2.onrender.com/api";

document.getElementById("year").textContent = new Date().getFullYear();

function toggleMenu() {
    document.querySelector(".nav-links").classList.toggle("show");
}

document.querySelectorAll(".nav-links a").forEach(link => {
    link.addEventListener("click", () => {
        document.querySelector(".nav-links").classList.remove("show");
    });
});

function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    })[char]);
}

function safeLink(url) {
    if (!url) return "";
    try {
        const parsed = new URL(url);
        if (!["http:", "https:"].includes(parsed.protocol)) return "";
        return parsed.href;
    } catch {
        return "";
    }
}

function createCard(title, details, links = []) {
    return `
        <div class="info-card">
            <h3>${escapeHTML(title)}</h3>
            ${details.filter(Boolean).map(item =>
                `<p>${escapeHTML(item)}</p>`
            ).join("")}
            <div class="card-links">
                ${links.filter(link => safeLink(link.url)).map(link =>
                    `<a href="${escapeHTML(safeLink(link.url))}"
                        target="_blank" rel="noopener noreferrer">
                        ${escapeHTML(link.label)}
                    </a>`
                ).join(" ")}
            </div>
        </div>
    `;
}

async function loadSection(endpoint, elementId, renderItem, emptyText) {
    const container = document.getElementById(elementId);

    try {
        const response = await fetch(`${API}/${endpoint}`);
        if (!response.ok) throw new Error("API request failed");

        const items = await response.json();

        container.innerHTML = items.length
            ? items.map(renderItem).join("")
            : `<p>${emptyText}</p>`;

    } catch (error) {
        console.error(endpoint, error);
        container.innerHTML =
            `<p>Unable to load data. Please check the backend.</p>`;
    }
}

// Skills
loadSection("skills", "skills-list", item =>
    createCard(item.name, [item.category]),
    "Skills will be added soon."
);

// Education
loadSection("education", "education-list", item =>
    createCard(item.degree, [
        item.institution,
        item.year,
        item.description
    ]),
    "Education details will be added soon."
);

// Projects
loadSection("projects", "projects-list", item =>
    createCard(item.title, [
        item.description,
        item.technologies ? "Technologies: " + item.technologies : ""
    ], [
        { label: "GitHub", url: item.github_link },
        { label: "Live Demo", url: item.live_link }
    ]),
    "Projects will be added soon."
);

// Certifications
loadSection("certifications", "certifications-list", item =>
    createCard(item.name, [
        item.organization,
        item.year
    ], [
        { label: "View Certificate", url: item.certificate_link }
    ]),
    "Certifications will be added soon."
);

// Experience
loadSection("experience", "experience-list", item =>
    createCard(item.role, [
        item.company,
        item.duration,
        item.description
    ]),
    "Experience details will be added soon."
);

// Contact form
document.getElementById("contact-form").addEventListener("submit", async function(event) {
    event.preventDefault();

    const status = document.getElementById("contact-status");
    const formData = new FormData(this);

    const message = {
        name: formData.get("name"),
        email: formData.get("email"),
        subject: formData.get("subject"),
        message: formData.get("message")
    };

    status.textContent = "Sending message...";

    try {
        const response = await fetch(`${API}/contact`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(message)
        });

        const result = await response.json();

        if (!response.ok) throw new Error(result.message);

        status.textContent = "Message sent successfully!";
        this.reset();

    } catch (error) {
        status.textContent = error.message || "Unable to send message.";
    }
});
