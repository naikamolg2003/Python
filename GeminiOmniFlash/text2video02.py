import base64
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

# Add a 3-minute HTTP timeout so requests never hang forever
client = genai.Client(http_options={"api_version": "v1beta", "timeout": 180})

print("Submitting video generation job...", flush=True)

# Start the job in the background so it returns an ID immediately
interaction = client.interactions.create(
    model="gemini-omni-1.2-flash",
    input="A marble rolling fast on a chain reaction style track, continuous smooth shot.",
    background=True
)

print(f"Job created! Interaction ID: {interaction.id}", flush=True)

# Poll for status every 10 seconds
while True:
    status_check = client.interactions.get(interaction.id)
    print(f"Current status: {status_check.status}...", flush=True)

    if status_check.status == "completed":
        print("Generation complete! Saving marble.mp4...", flush=True)
        with open("marble.mp4", "wb") as f:
            f.write(base64.b64decode(status_check.output_video.data))
        print("Saved successfully!")
        break
    elif status_check.status in ["failed", "cancelled"]:
        print(f"Job ended with status: {status_check.status}")
        print(status_check)
        break

    time.sleep(10)