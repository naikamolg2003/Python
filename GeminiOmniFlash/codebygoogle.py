from dotenv import load_dotenv
from google import genai

load_dotenv()
# Automatically reads the GEMINI_API_KEY environment variable
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain what a Large Language Model is in 3 simple sentences.",
)

print("Model Response:")
print(response.text)