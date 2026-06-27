def recommend_roles(skills):
    roles=[]
    if "Machine Learning" in skills or "Deep Learning" in skills:
        roles.append("Data Scientist")
    if "SQL" in skills or "Power BI" in skills:
        roles.append("Data Analyst")
    if "Generative AI" in skills or "LangChain" in skills:
        roles.append("AI Engineer")
    return roles