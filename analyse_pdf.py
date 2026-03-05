import os
import requests
from dotenv import load_dotenv

load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Weighted required backend skills
REQUIRED_SKILLS = {
    "flask": 15,
    "django": 15,
    "rest": 15,
    "postgresql": 10,
    "mysql": 10,
    "docker": 15,
    "aws": 20
}


def calculate_skill_match(resume_text):
    resume_text = resume_text.lower()
    score = 0
    matched_skills = []
    missing_skills = []

    for skill, weight in REQUIRED_SKILLS.items():
        if skill in resume_text:
            score += weight
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    if score > 100:
        score = 100

    return score, matched_skills, missing_skills


def get_ai_feedback(resume_text, job_description):

    if not OPENROUTER_API_KEY:
        return "API key not found. Please check your .env file."

    prompt = f"""
    Resume:
    {resume_text[:2000]}

    Job Description:
    {job_description}

    Provide:
    1. Improvement suggestions
    2. Short professional summary
    """

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "meta-llama/llama-3-8b-instruct",
                "temperature": 0,
                "messages": [
                    {"role": "user", "content": prompt}
                ]
            },
            timeout=30
        )

        if response.status_code != 200:
            return f"API Error: {response.text}"

        result = response.json()
        return result["choices"][0]["message"]["content"]

    except Exception as e:
        return f"Error: {str(e)}"