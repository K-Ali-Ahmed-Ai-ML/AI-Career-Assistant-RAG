def calculate_ats_score(skills):

    required_skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Pandas",
        "NumPy",
        "Power BI",
        "Tableau"
    ]

    matched = 0

    for skill in required_skills:
        if skill in skills:
            matched += 1

    score = (matched / len(required_skills)) * 100

    return round(score)

def missing_skills(skills):

    required_skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Pandas",
        "NumPy",
        "Power BI",
        "Tableau"
    ]

    missing = []

    for skill in required_skills:
        if skill not in skills:
            missing.append(skill)

    return missing