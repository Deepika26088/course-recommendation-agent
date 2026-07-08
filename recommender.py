import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def recommend_courses(background, skills, goal):

    prompt = f"""
You are an AI Career Advisor.

Student Background:
{background}

Current Skills:
{skills}

Career Goal:
{goal}

Recommend exactly 5 courses.

For each course provide:
- Course Name
- Why it is recommended

Keep the answer clear and concise.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
    )

    return response.choices[0].message.content