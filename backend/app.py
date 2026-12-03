from datetime import datetime
import os
import smtplib
from email.message import EmailMessage

from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import inspect, text

# --------------------------------------------------
# APP CONFIGURATION
# --------------------------------------------------

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///portfolio.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JSON_SORT_KEYS"] = False

db = SQLAlchemy(app)


# Allow the frontend opened with VS Code Live Server to call this API.
# No extra CORS package is required.
@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


# --------------------------------------------------
# DATABASE MODELS
# --------------------------------------------------

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    technologies = db.Column(db.String(300))
    github_link = db.Column(db.String(300))
    live_link = db.Column(db.String(300))


class Skill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100))


class Education(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    degree = db.Column(db.String(150), nullable=False)
    institution = db.Column(db.String(200), nullable=False)
    year = db.Column(db.String(50))
    description = db.Column(db.Text)


class Certification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    organization = db.Column(db.String(200))
    year = db.Column(db.String(50))
    certificate_link = db.Column(db.String(300))


class Experience(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    role = db.Column(db.String(150), nullable=False)
    company = db.Column(db.String(200))
    duration = db.Column(db.String(100))
    description = db.Column(db.Text)


class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    subject = db.Column(db.String(200))
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


# --------------------------------------------------
# DATABASE INITIALIZATION / SAFE SQLITE UPDATE
# --------------------------------------------------

with app.app_context():
    db.create_all()

    # Add the subject column to an older contact table if it already exists.
    # This preserves previously saved contact messages.
    inspector = inspect(db.engine)
    if "contact" in inspector.get_table_names():
        contact_columns = [column["name"] for column in inspector.get_columns("contact")]
        if "subject" not in contact_columns:
            with db.engine.begin() as connection:
                connection.execute(
                    text("ALTER TABLE contact ADD COLUMN subject VARCHAR(200)")
                )


# --------------------------------------------------
# HOME / HEALTH CHECK
# --------------------------------------------------

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "success",
        "message": "Portfolio Backend is Running!"
    }), 200


# --------------------------------------------------
# PROJECTS API
# --------------------------------------------------

@app.route("/api/projects", methods=["GET"])
def get_projects():
    projects = Project.query.order_by(Project.id.desc()).all()

    return jsonify([
        {
            "id": item.id,
            "title": item.title,
            "description": item.description,
            "technologies": item.technologies,
            "github_link": item.github_link,
            "live_link": item.live_link
        }
        for item in projects
    ]), 200


# --------------------------------------------------
# SKILLS API
# --------------------------------------------------

@app.route("/api/skills", methods=["GET"])
def get_skills():
    skills = Skill.query.order_by(Skill.id.asc()).all()

    return jsonify([
        {
            "id": item.id,
            "name": item.name,
            "category": item.category
        }
        for item in skills
    ]), 200


# --------------------------------------------------
# EDUCATION API
# --------------------------------------------------

@app.route("/api/education", methods=["GET"])
def get_education():
    education_items = Education.query.order_by(Education.id.desc()).all()

    return jsonify([
        {
            "id": item.id,
            "degree": item.degree,
            "institution": item.institution,
            "year": item.year,
            "description": item.description
        }
        for item in education_items
    ]), 200


# --------------------------------------------------
# CERTIFICATIONS API
# --------------------------------------------------

@app.route("/api/certifications", methods=["GET"])
def get_certifications():
    certifications = Certification.query.order_by(Certification.id.desc()).all()

    return jsonify([
        {
            "id": item.id,
            "name": item.name,
            "organization": item.organization,
            "year": item.year,
            "certificate_link": item.certificate_link
        }
        for item in certifications
    ]), 200


# --------------------------------------------------
# EXPERIENCE API
# --------------------------------------------------

@app.route("/api/experience", methods=["GET"])
def get_experience():
    experiences = Experience.query.order_by(Experience.id.desc()).all()

    return jsonify([
        {
            "id": item.id,
            "role": item.role,
            "company": item.company,
            "duration": item.duration,
            "description": item.description
        }
        for item in experiences
    ]), 200


# --------------------------------------------------
# EMAIL NOTIFICATION CONFIGURATION
# --------------------------------------------------

# Set these environment variables in PowerShell before starting Flask:
# PORTFOLIO_RECEIVER_EMAIL = your Gmail address (where contact messages arrive)
# PORTFOLIO_SENDER_EMAIL = your Gmail address (used to send notifications)
# PORTFOLIO_APP_PASSWORD = your 16-character Google App Password
#
# Do not put your normal Gmail password or App Password in this source file.

def send_contact_notification(name, sender_email, subject, message_text):
    receiver_email = os.getenv("PORTFOLIO_RECEIVER_EMAIL")
    gmail_address = os.getenv("PORTFOLIO_SENDER_EMAIL")
    app_password = os.getenv("PORTFOLIO_APP_PASSWORD")

    if not receiver_email or not gmail_address or not app_password:
        app.logger.warning(
            "Contact message saved, but email settings are missing. "
            "Set PORTFOLIO_RECEIVER_EMAIL, PORTFOLIO_SENDER_EMAIL "
            "and PORTFOLIO_APP_PASSWORD."
        )
        return False

    email_message = EmailMessage()
    email_message["Subject"] = f"Portfolio Contact: {subject or 'New message'}"
    email_message["From"] = gmail_address
    email_message["To"] = receiver_email
    email_message["Reply-To"] = sender_email
    email_message.set_content(
        f"New message received from your portfolio website.\\n\\n"
        f"Name: {name}\\n"
        f"Email: {sender_email}\\n"
        f"Subject: {subject or 'Not provided'}\\n\\n"
        f"Message:\\n{message_text}"
    )

    try:
        with smtplib.SMTP("smtp.gmail.com", 587, timeout=20) as server:
            server.starttls()
            server.login(gmail_address, app_password)
            server.send_message(email_message)
        return True
    except Exception:
        app.logger.exception("Contact message was saved, but email notification failed")
        return False


# --------------------------------------------------
# CONTACT API
# --------------------------------------------------

@app.route("/api/contact", methods=["POST", "OPTIONS"])
def create_contact_message():
    if request.method == "OPTIONS":
        return "", 204

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Please send the form data as JSON."
        }), 400

    name = str(data.get("name") or "").strip()
    email = str(data.get("email") or "").strip()
    subject = str(data.get("subject") or "").strip()
    message_text = str(data.get("message") or "").strip()

    if not name or not email or not message_text:
        return jsonify({
            "status": "error",
            "message": "Name, email and message are required."
        }), 400

    if len(name) > 100 or len(email) > 120 or len(subject) > 200:
        return jsonify({
            "status": "error",
            "message": "Name, email or subject is too long."
        }), 400

    if len(message_text) > 5000:
        return jsonify({
            "status": "error",
            "message": "Message must be 5000 characters or fewer."
        }), 400

    if "@" not in email or "." not in email.rsplit("@", 1)[-1]:
        return jsonify({
            "status": "error",
            "message": "Please enter a valid email address."
        }), 400

    contact_message = Contact(
        name=name,
        email=email,
        subject=subject or None,
        message=message_text
    )

    try:
        db.session.add(contact_message)
        db.session.commit()
    except Exception:
        db.session.rollback()
        app.logger.exception("Could not save contact message")
        return jsonify({
            "status": "error",
            "message": "Could not save your message. Please try again later."
        }), 500

    # Send an email notification after the database save succeeds.
    # A mail failure does not delete the visitor's saved message.
    email_sent = send_contact_notification(
        name=name,
        sender_email=email,
        subject=subject,
        message_text=message_text
    )

    return jsonify({
        "status": "success",
        "message": "Your message has been received successfully.",
        "email_notification": "sent" if email_sent else "not_sent"
    }), 201


# --------------------------------------------------
# ERROR HANDLING
# --------------------------------------------------

@app.errorhandler(404)
def not_found(_error):
    return jsonify({
        "status": "error",
        "message": "The requested API endpoint was not found."
    }), 404


@app.errorhandler(500)
def internal_server_error(_error):
    db.session.rollback()
    return jsonify({
        "status": "error",
        "message": "An internal server error occurred."
    }), 500


# --------------------------------------------------
# RUN APPLICATION
# --------------------------------------------------

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
