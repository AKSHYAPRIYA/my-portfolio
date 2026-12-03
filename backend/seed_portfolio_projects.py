from app import app, db, Project

projects = [
    {
        "title": "CloudNest – Cloud-Based Productivity Platform with Agentic AI",
        "description": (
            "A cloud-based productivity platform that brings PDF, image, text, "
            "developer and AI tools together in one workspace. Its Agentic AI "
            "module is designed to understand a user's task and help generate "
            "the requested output."
        ),
        "technologies": "Python, Flask, HTML, CSS, JavaScript, SQLite, Agentic AI",
        "github_link": "",
        "live_link": ""
    },
    {
        "title": "Customer Churn Prediction",
        "description": (
            "A machine learning project that predicts whether a bank customer "
            "may leave the bank. It includes data preprocessing, SMOTE for "
            "class imbalance, Logistic Regression, Random Forest, model "
            "evaluation and feature importance analysis."
        ),
        "technologies": (
            "Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, "
            "Imbalanced-learn (SMOTE)"
        ),
        "github_link": "",
        "live_link": ""
    }
]

with app.app_context():
    added = 0

    for item in projects:
        existing = Project.query.filter_by(title=item["title"]).first()
        if existing:
            continue

        db.session.add(Project(**item))
        added += 1

    db.session.commit()
    print(f"Added {added} project(s).")
    print("Existing projects were kept; no duplicates were added.")
