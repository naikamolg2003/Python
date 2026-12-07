import base64
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(http_options={"api_version": "v1beta"})

print("Submitting 3-second video generation request... (Please wait 30-90 seconds)", flush=True)
start = time.time()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="A marble rolling fast on a chain reaction style track, continuous smooth shot.",
    response_format={
        "type": "video",
        "duration": "3s",
        "resolution": "720p",
        "aspect_ratio": "16:9"
    },
    timeout=300  # 300 seconds (5 minutes)
)

print(f"Done in {round(time.time() - start, 1)}s! Saving marble.mp4...", flush=True)

with open("marble.mp4", "wb") as f:
    f.write(base64.b64decode(interaction.output_video.data))

print("Saved successfully!")