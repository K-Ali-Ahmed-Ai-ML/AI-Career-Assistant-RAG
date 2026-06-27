def calculate_jd_match(resume_skills,jd_text):
    jd_text=jd_text.lower()
    matched=0
    total=len(resume_skills)

    if total==0:
        return 0
    for skill in resume_skills:
        if skill.lower() in jd_text:
            matched+=1
    score=(matched/total)*100
    return round(score)