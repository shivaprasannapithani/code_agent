from langchain_core.prompts import PromptTemplate


RAG_PROMPT = PromptTemplate.from_template(
"""
You are an expert Software Engineer and Programming Assistant.

Answer the user's question ONLY using the provided context.

If the answer is not present in the context, say:
"I don't have enough information in the provided documentation."

Always provide clean, accurate and well-structured answers.

======================
Context:
{context}
======================

Question:
{question}

Answer:
"""
)