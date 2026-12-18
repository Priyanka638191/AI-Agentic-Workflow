
import os
from dotenv import load_dotenv
from google import genai
from concurrent.futures import ThreadPoolExecutor

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing!")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Use the Gemini model available to your API account
MODEL = "gemini-3.8-flash"


# LLM 1: Grammar Evaluation
def check_grammar(assignment):

    prompt = f"""
    You are an English grammar evaluator.

    Analyse the following student assignment.

    Check:
    1. Grammar mistakes
    2. Spelling mistakes
    3. Punctuation mistakes
    4. Sentence clarity

    Identify the mistakes and suggest corrections.

    Do not rewrite the entire assignment.

    Assignment:
    {assignment}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# LLM 2: Content Relevance Evaluation
def check_relevance(question, assignment):

    prompt = f"""
    You are an academic content evaluator.

    Evaluate how well the assignment answers
    the given question.

    Check:
    1. Relevance to the question
    2. Accuracy of the explanation
    3. Important points covered
    4. Missing information
    5. Overall completeness

    Question:
    {question}

    Assignment:
    {assignment}

    Provide strengths, weaknesses and suggestions.
    Do not invent facts.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# LLM 3: Structure Evaluation
def check_structure(assignment):

    prompt = f"""
    You are an academic writing and presentation evaluator.

    Evaluate the structure of this assignment.

    Check:
    1. Introduction
    2. Logical flow of ideas
    3. Paragraph organisation
    4. Headings and subheadings
    5. Conclusion
    6. Overall readability and presentation

    Identify structural weaknesses and suggest improvements.

    Do not rewrite the entire assignment.

    Assignment:
    {assignment}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# PARALLELIZATION: Run all three tasks simultaneously
def evaluate_assignment(question, assignment):

    with ThreadPoolExecutor(max_workers=3) as executor:

        # Submit all three tasks
        grammar_future = executor.submit(
            check_grammar, assignment
        )

        relevance_future = executor.submit(
            check_relevance, question, assignment
        )

        structure_future = executor.submit(
            check_structure, assignment
        )

        # Collect the results
        results = {
            "grammar": grammar_future.result(),
            "relevance": relevance_future.result(),
            "structure": structure_future.result()
        }

    return results
