
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing!")

# Connect to Gemini
client = genai.Client(api_key=api_key)

MODEL = "gemini-4-hydrogen"


def classify_query(query):

    prompt = f"""
    You are a college helpdesk query classifier.

    Classify the student's question into exactly
    ONE of these categories:

    ADMISSION
    EXAMINATION
    FEES
    PLACEMENT
    OTHER

    Classification guidelines:

    ADMISSION:
    Questions about admission, eligibility,
    applications and required documents.

    EXAMINATION:
    Questions about exams, timetables,
    results and hall tickets.

    FEES:
    Questions about tuition fees, payments,
    scholarships and fee receipts.

    PLACEMENT:
    Questions about campus placements,
    companies, interviews and internships.

    OTHER:
    Questions that do not belong to the
    above categories.

    Student Question:
    {query}

    Return ONLY the category name.
    Do not provide explanations.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    category = response.text.strip().upper()

    # Validate the returned category
    valid_categories = [
        "ADMISSION",
        "EXAMINATION",
        "FEES",
        "PLACEMENT",
        "OTHER"
    ]

    if category not in valid_categories:
        return "OTHER"

    return category
