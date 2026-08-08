import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
   raise ValueError("GEMINI_API_KEY environment variable is not configured")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_resume(jd, resume):

    prompt = f"""
You are an expert HR recruiter and AI resume screening system.

Analyze the candidate's resume against the job description.

JOB DESCRIPTION:
{jd}

RESUME:
{resume}

Provide the following:

1. Match Score out of 100
2. Matched Skills
3. Missing Skills
4. Experience Match
5. Education Match
6. Strengths
7. Weaknesses
8. Final Hiring Recommendation

Give clear, professional and concise reasoning.
"""

    response = model.generate_content(prompt)

    return response.text