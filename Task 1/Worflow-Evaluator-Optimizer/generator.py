
import os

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


def generate_answer(question, feedback=None, previous_answer=None):

    if feedback is None:

        prompt = f"""
        You are an academic writing assistant.

        Write a clear and informative answer
        for the following assignment question.

        QUESTION:
        {question}

        Include relevant explanations and examples.
        Use appropriate paragraphs and headings.
        """

    else:

        prompt = f"""
        You are an academic writing assistant.

        Improve the previous answer using the
        evaluator's feedback.

        QUESTION:
        {question}

        PREVIOUS ANSWER:
        {previous_answer}

        EVALUATOR FEEDBACK:
        {feedback}

        Instructions:
        - Address all relevant feedback.
        - Correct factual or grammatical issues.
        - Improve clarity and completeness.
        - Do not introduce unrelated information.
        - Return the complete improved answer.
        """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text
