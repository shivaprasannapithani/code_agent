from openai import OpenAI
from config import OPENROUTER_API_KEY

client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)


def generate_code(prompt: str):
    response = client.chat.completions.create(
        model="cohere/north-mini-code:free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


def stream_generate_code(prompt: str):
    stream = client.chat.completions.create(
        model="cohere/north-mini-code:free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        stream=True
    )

    print("\n========== STREAM START ==========\n")

    for chunk in stream:

        print(chunk)  # Debug: print the raw chunk

        if not chunk.choices:
            continue

        delta = chunk.choices[0].delta

        if delta and delta.content:
            token = delta.content

            print(f"Token: {repr(token)}")  # Debug

            yield token

    print("\n========== STREAM END ==========\n")