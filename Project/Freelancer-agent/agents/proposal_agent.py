from openai import OpenAI
from dotenv import load_dotenv
import os

REQUIRED_FIELDS = [
    "client_name",
    "project_title",
    "project_description",
    "deliverables",
    "timeline",
    "freelancer_name"
]

FIELD_QUESTIONS = {
    "client_name": "Who is the client?",
    "project_title": "What is the project title?",
    "project_description": "Describe the project.",
    "deliverables": "What are the deliverables?",
    "timeline": "What is the timeline?",
    "freelancer_name": "What is your name?"
}

def get_missing_fields(proposal_data):
    missing = []

    for field in REQUIRED_FIELDS:
        if field not in proposal_data or not proposal_data[field]:
            missing.append(field)

    return missing


# Load environment variables
load_dotenv()

# OpenAI client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


# Generate proposal
def generate_proposal(proposal_data):
    with open("prompts/proposal_prompt.md", "r") as file:
        base_prompt = file.read()

    full_prompt = f"""
    {base_prompt}
    Please generate a Proposal for the following details:
    Client Name: {proposal_data['client_name']}
    Project Title: {proposal_data['project_title']}
    Project Description: {proposal_data['project_description']}
    Deliverables: {proposal_data['deliverables']}
    Timeline: {proposal_data['timeline']}
    Freelancer Name: {proposal_data['freelancer_name']}

    professional proposals from a brief understanding Project Title , Project Description and Deliverables
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": full_prompt
            }
        ]
    )

    return response.choices[0].message.content