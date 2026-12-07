import requests

import base64

base64_images = {}

with open("image_0.jpg", "rb") as f:
    base64_images[0] = base64.b64encode(f.read()).decode()
with open("image_1.jpg", "rb") as f:
    base64_images[1] = base64.b64encode(f.read()).decode()

invoke_url = "https://ai.api.nvidia.com/v1/retrieval/nvidia/nemotron-3.5-rerank-1b/reranking"

headers = {
    "Authorization": "Bearer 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",
    "Accept": "application/json",
}

payload = {
    "model": "nvidia/nemotron-3.5-rerank-1b",
    "query": {
        "text": "Comment on the following images and provide a brief description of each."
    },
    "passages": [
        {
            "text": "calm, reflective alpine lakes surrounded by evergreen forests and rugged mountain peaks under crisp daylight and sunrise skies"
            , "image": f"data:image/jpeg;base64,{base64_images[0]}"
            
        },
        {
            "text": " inviting café spaces featuring warm wood tones, pendant lighting, indoor greenery, espresso bars, and comfortable seating arrangements"
            , "image": f"data:image/jpeg;base64,{base64_images[1]}"
            
        }
    ]
}

session = requests.Session()
response = session.post(invoke_url, headers=headers, json=payload)

response.raise_for_status()
response_body = response.json()
print(response_body)
