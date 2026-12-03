from app import app, db, Skill, Education

# Only add records that do not already exist, so rerunning this file
# will not create duplicate entries.

skills = [
    ("MS Office", "Office Tools"),
    ("Python", "Programming - Basics"),
    ("HTML", "Web Development"),
    ("CSS", "Web Development"),
    ("JavaScript", "Programming - Basics"),
    ("Flask", "Python Framework - Basic project experience"),
    ("SQLite", "Database - Basic project experience"),
    ("SQLAlchemy", "Database Toolkit - Basic project experience"),
    ("GitHub", "Version Control / Project Hosting"),
]

education = [
    {
        "degree": "MCA",
        "institution": "Pondicherry University, Karaikal Campus",
        "year": "2027 (Expected)",
        "description": "Postgraduate studies in Computer Applications."
    },
    {
        "degree": "B.Sc. Computer Science",
        "institution": "Avvaiyar Government College for Women, Karaikal",
        "year": "2025",
        "description": "Undergraduate studies in Computer Science."
    },
]

with app.app_context():
    added_skills = 0
    for name, category in skills:
        exists = Skill.query.filter_by(name=name).first()
        if not exists:
            db.session.add(Skill(name=name, category=category))
            added_skills += 1

    added_education = 0
    for item in education:
        exists = Education.query.filter_by(
            degree=item["degree"],
            institution=item["institution"]
        ).first()
        if not exists:
            db.session.add(Education(**item))
            added_education += 1

    db.session.commit()

    print(f"Added {added_skills} skills.")
    print(f"Added {added_education} education records.")
    print("Existing records were kept; no duplicates were added.")
