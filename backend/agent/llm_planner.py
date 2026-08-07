import json

from openai import OpenAI

from config import OPENROUTER_API_KEY


client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)


class LLMPlanner:

    def create_plan(self, query: str):

        prompt = f"""
You are an AI Planner.

You must decide which tool should answer the user's request.

Available tools:

1. rag
Use when:
- Question is about uploaded documents
- Question is about repository contents
- Needs retrieved context

2. code
Use when:
- User wants code
- User wants implementation
- User wants debugging

3. general
Use when:
- General conversation
- Greetings
- Simple explanations

Return ONLY valid JSON.

Example:

{{
    "tool":"rag",
    "reason":"Question requires document retrieval."
}}

User Question:

{query}
"""

        response = client.chat.completions.create(
            model="cohere/north-mini-code:free",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        content = response.choices[0].message.content.strip()

        return json.loads(content)