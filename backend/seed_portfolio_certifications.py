from app import app, db, Certification

certifications = [
    {
        "name": "JavaScript Fundamentals",
        "organization": "GreatStack",
        "year": "2026",
    },
    {
        "name": "Crash Course in Artificial Intelligence",
        "organization": "Great Learning Academy",
        "year": "2024",
    },
    {
        "name": "Ethical Hacker",
        "organization": "Cisco Networking Academy",
        "year": "2026",
    },
    {
        "name": "Introduction to Cybersecurity",
        "organization": "Cisco Networking Academy",
        "year": "2026",
    },
    {
        "name": "Networking Basics",
        "organization": "Cisco Networking Academy",
        "year": "2026",
    },
    {
        "name": "Introduction to Cybersecurity Awareness",
        "organization": "HP LIFE",
        "year": "2026",
    },
    {
        "name": "Introduction to Image Generation with Google Cloud",
        "organization": "Udacity (in collaboration with Google Cloud)",
        "year": "2026",
    },
    {
        "name": "Typewriting English - Senior Grade (45 WPM, First Class)",
        "organization": "Government of Tamil Nadu, Department of Technical Education",
        "year": "2023",
    },
    {
        "name": "Typewriting Tamil - Senior Grade (45 WPM, First Class)",
        "organization": "Government of Tamil Nadu, Department of Technical Education",
        "year": "2025",
    },
    {
        "name": "Computer Office Automation (COA)",
        "organization": "Government of Tamil Nadu, Department of Technical Education",
        "year": "2025",
    },
]

with app.app_context():
    added = 0

    for item in certifications:
        exists = Certification.query.filter_by(
            name=item["name"],
            organization=item["organization"]
        ).first()

        if exists:
            print(f'Already exists: {item["name"]}')
            continue

        db.session.add(Certification(**item))
        added += 1

    db.session.commit()
    print(f"Added {added} certifications.")
    print("COA certificate included.")
