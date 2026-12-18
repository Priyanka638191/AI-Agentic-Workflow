
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

# Create Gemini client
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.8-flash"


# STEP 1: Generate marketing content
def generate_content(product, description, audience, tone):

    prompt = f"""
    You are a professional marketing content writer.

    Create marketing content using these details:

    Product: {product}
    Description: {description}
    Target Audience: {audience}
    Tone: {tone}

    Write:
    1. An attractive headline
    2. A short promotional description
    3. A call to action

    Do not invent product features or unsupported claims.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# STEP 2: Review marketing content
def review_content(content):

    prompt = f"""
    You are a professional marketing editor.

    Review the following marketing content.

    Check:
    1. Grammar and spelling
    2. Clarity and readability
    3. Marketing tone
    4. Audience relevance
    5. Unsupported claims

    Improve the content while preserving its original meaning.
    Do not invent product features or facts.

    Marketing Content:
    {content}

    Return the improved marketing content.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text


# STEP 3: Translate marketing content
def translate_content(content, language):

    prompt = f"""
    You are a professional translator.

    Translate the following marketing content into {language}.

    Instructions:
    1. Preserve the original meaning.
    2. Maintain the marketing tone.
    3. Use natural and fluent language.
    4. Do not add new information.

    Marketing Content:
    {content}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text
