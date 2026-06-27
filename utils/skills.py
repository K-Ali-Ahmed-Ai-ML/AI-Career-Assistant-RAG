def extract_skills(text):

    skills_list = [

        "Python",
        "SQL",
        "Machine Learning",
        "Deep Learning",
        "NLP",
        "Power BI",
        "Tableau",
        "Pandas",
        "NumPy",
        "Scikit-learn",
        "TensorFlow",
        "PyTorch",
        "Generative AI",
        "LangChain",
        "Streamlit",
        "Git",
        "GitHub"

    ]

    found_skills = []

    text_lower = text.lower()

    for skill in skills_list:

        if skill.lower() in text_lower:
            found_skills.append(skill)

    return found_skills