
import os
from dotenv import load_dotenv
from anthropic import Anthropic

# Load API key from .env
load_dotenv()

# Connect to Claude
client = Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

# Send a test prompt
message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=200,
    messages=[
        {
            "role": "user",
            "content": "Explain prompt chaining in simple words."
        }
    ]
)

# Display Claude's response
print(message.content[0].text)
