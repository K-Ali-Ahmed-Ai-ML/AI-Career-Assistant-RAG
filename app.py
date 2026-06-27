from langchain_ollama import OllamaLLM
import streamlit as st
from pypdf import PdfReader
import re

from utils.parser import(clean_resume_text,extract_email,extract_phone)
from utils.skills import extract_skills
from utils.ats import(calculate_ats_score,missing_skills)
from utils.roles import recommend_roles
from utils.ai_review import ai_resume_review
from utils.jd_match import calculate_jd_match
from utils.career_advisor import generate_career_advice

# ---- Streamlit UI ----
st.set_page_config(
    page_title="AI Career Assistant",
    page_icon="🚀"
)

st.title("🚀 AI Career Assistant")

st.write(
    "Upload your resume and get AI-powered career insights."
)

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

target_role = st.selectbox(
    "Select Target Role",
    [
        "Data Scientist",
        "Data Analyst",
        "AI Engineer"
    ]
)
job_description=st.text_area("Paste Job Description",height=200)

if st.button("Analyze Resume"):

    if uploaded_file is not None:

        pdf = PdfReader(uploaded_file)

        text = ""

        for page in pdf.pages:

            page_text = page.extract_text()

        
            if page_text:
                text += page_text

        fixed_text=clean_resume_text(text)

        email = extract_email(fixed_text)

        phone = extract_phone(fixed_text)

        skills = extract_skills(fixed_text)

        ats_score=calculate_ats_score(skills)

        missing=missing_skills(skills)

        roles=recommend_roles(skills)

        with st.spinner("Generating Career Advice ..."):
            career_advice=generate_career_advice(fixed_text[:2000],target_role)

        jd_score=calculate_jd_match(skills,job_description)

        with st.spinner("AI is analyzing your resume..."):
            review=ai_resume_review(fixed_text[:2000],target_role)

        st.success(
            f"Resume uploaded successfully for {target_role}"
        )

        st.subheader("📄 Resume Information")

        col1, col2 =st.columns(2)
        with col1:
            st.write("Email :")
            st.info(email)
        with col2:
            st.write("Phone Number :")
            st.info(phone)

        with st.expander(" View Extracted Skills :"):
            st.write(skills)

        st.metric(label="ATS Score",value=f"{ats_score}/100")

        st.metric(label="Resume-JD Match",value=f"{jd_score}%")

        st.subheader("Missing Skills")

        st.write(missing)

        st.subheader("Recommended Roles")
        for role in roles:
            st.success(role)

        st.subheader("AI Resume Review")
        st.write(review)

        st.subheader("Resume Preview")

        with st.expander("Resume Preview :"):
            st.text_area(
                "Resume Content",
                 text[:2000],
                height=300
            )

        st.subheader("RAG CAREER Advisor")
        st.write(career_advice)

    else:

        st.warning(
            "Please upload a resume first."
        )