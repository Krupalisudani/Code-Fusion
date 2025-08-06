import openai
import os
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def answer_questions(scene_summary):
    prompt = f"""
Based on this video scene:

"{scene_summary}"

Answer:
1. Most unexpected event?
2. Camera vehicle reaction?
3. Scene summary?
4. Type of vehicle with camera?
5. Detailed description?
"""

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response['choices'][0]['message']['content']
    except Exception as e:
        return f"⚠️ Error from OpenAI: {e}"
