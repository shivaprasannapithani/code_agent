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
You are an AI Agent Planner.

Choose the best tool for the user's request.

Available tools:

1. rag
Use when the question requires information from:
- Uploaded documents
- Indexed source code
- Documentation
- PDFs
- Text files

2. code
Use when the user wants:
- Code generation
- Code implementation
- Debugging
- Code modification

3. github
Use when the user asks about:
- A GitHub repository
- Repository architecture
- Repository files
- Repository structure
- Cloning or analyzing a repository
- Understanding a codebase

4. general
Use for:
- Greetings
- General conversation
- Questions that don't require external context

Return ONLY valid JSON.

Example:

{{
    "tool": "rag",
    "reason": "The question requires retrieving information from indexed documents."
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