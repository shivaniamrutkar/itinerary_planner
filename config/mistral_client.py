import requests
from config.mistral_config import MISTRAL_API_KEY, MISTRAL_API_URL, MODEL_NAME

def call_mistral(prompt):
    headers = {
        "Authorization": f"Bearer {MISTRAL_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }

    response = requests.post(
        MISTRAL_API_URL,
        headers=headers,
        json=payload
    )

    if response.status_code != 200:
        return "Mistral API error or quota exceeded."

    data = response.json()
    return data["choices"][0]["message"]["content"]