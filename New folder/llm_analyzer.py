import os
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def analyze_resume(resume, job):

    prompt = f"""
    You are an AI Resume Analyzer.

    Analyze the following resume based on the job description.

    RESUME:
    {resume}

    JOB DESCRIPTION:
    {job}

    Return ONLY valid JSON with these fields:
    {{
        "candidate_name": "Name",
        "email": "Email",
        "skills": ["Python", "Java"],
        "education": ["Degree"],
        "experience": "Experience summary",
        "match_score": 80,
        "matched_skills": ["Python"],
        "missing_skills": ["AWS"],
        "strengths": ["Good technical skills"],
        "improvements": ["Add projects"],
        "summary": "Resume summary"
    }}

    Match score must be an integer from 0 to 100.
    Do not invent candidate information.
    Use null or empty lists for missing information.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    result = response.text.strip()

    if result.startswith("```"):
        result = result.split("\n", 1)[1]
        result = result.rsplit("```", 1)[0]

    return json.loads(result)