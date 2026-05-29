from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def detect_intent(user_message):
    prompt = f"""
    Classify the user's request into one of these categories:

    proposal
    invoice
    reminder
    query
    general

    User message:
    {user_message}

    Return only the category name.
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    intent = response.choices[0].message.content.strip().lower()

    return intent