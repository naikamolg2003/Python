from google import genai
from google.genai import types
from dotenv import load_dotenv
# Automatically reads GEMINI_API_KEY from your environment
load_dotenv()
client = genai.Client()

print("--- 1. Streaming + Configurable Thinking ---")
stream = client.models.generate_content_stream(
    model="gemini-4-hydrogen",
    contents="Write a concise Python function to check if a directed graph has a cycle.",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_level="MEDIUM"  # Options: LOW, MEDIUM, HIGH (default), XHIGH
        )
    ),
)

for chunk in stream:
    print(chunk.text, end="", flush=True)

print("\n\n--- 2. Built-in Code Execution ---")
response = client.models.generate_content(
    model="gemini-4-hydrogen",
    contents="Calculate the sum of the first 50 prime numbers by writing and running Python code.",
    config=types.GenerateContentConfig(
        tools=[types.Tool(code_execution=types.ToolCodeExecution())]
    ),
)

print(response.text)
