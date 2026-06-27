from langchain_ollama import OllamaLLM
from utils.rag_engine import retrieve_career_info

llm = OllamaLLM(model="phi3")

def generate_career_advice(
        resume_text,
        target_role):

    career_context = retrieve_career_info(
        target_role
    )

    prompt = f"""
You are an expert AI Career Advisor.

Career Information:
{career_context}

Candidate Resume:
{resume_text}

Target Role:
{target_role}

Give:

1. Resume Summary

2. Strengths

3. Missing Skills

4. Career Advice

5. Learning Roadmap

6. Final Recommendation
"""

    response = llm.invoke(prompt)

    return response