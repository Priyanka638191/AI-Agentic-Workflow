
import os
import json

from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing!")

# Connect to Gemini
client = genai.Client(api_key=api_key)

MODEL = "gemini-4-hydrogen"


def evaluate_answer(question, answer):

    prompt = f"""
    You are an academic assignment evaluator.

    Evaluate the given answer based on the assignment question.

    QUESTION:
    {question}

    ANSWER:
    {answer}

    Evaluate these criteria:
    1. Relevance
    2. Accuracy
    3. Completeness
    4. Clarity and structure

    Give each criterion a score from 1 to 10.

    Calculate an overall score out of 10.

    If the overall score is 8 or above AND there are no
    major factual errors, set approved to true.
    Otherwise, set approved to false.

    Provide specific and actionable feedback.

    Return your evaluation in JSON format with:
    - relevance_score
    - accuracy_score
    - completeness_score
    - clarity_score
    - overall_score
    - approved
    - feedback
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    evaluation = json.loads(response.text)

    return evaluation
