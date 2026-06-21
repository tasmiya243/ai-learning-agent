from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

def analyze_student(data):

    prompt = f"""
    Analyze this student:

    Hobbies: {data.get('hobbies')}
    Interests: {data.get('interests')}
    Goal: {data.get('goal')}
    Schedule: {data.get('schedule')}

    Give:
    1. Learning Style
    2. Recommended Topics
    3. Study Suggestions
    """

    response = client.chat.completions.create(
        model="qwen/qwen3-30b-a3b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content