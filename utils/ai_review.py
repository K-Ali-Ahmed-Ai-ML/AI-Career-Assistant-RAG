from langchain_ollama import OllamaLLM

llm=OllamaLLM(model="phi3")

def ai_resume_review(resume_text, target_role):

    prompt = f"""
    You are an expert resume reviewer.

    Target Role: {target_role}

    Resume:
    {resume_text}

    Give:

    1. Resume Summary
    2. Strengths
    3. Missing Skills
    4. ATS Improvement Suggestions
    5. Final Recommendation

    Keep the response concise.
    """

    response = llm.invoke(prompt)

    return response