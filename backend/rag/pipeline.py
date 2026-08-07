from rag.retriever import HybridRetriever
from services.llm_service import generate_code, stream_generate_code
from memory.chat_history import get_chat_history


class RAGPipeline:

    def __init__(self):
        self.retriever = HybridRetriever()

    def ask(self, question: str):

        # Get chat history
        session_id = "default"
        history = get_chat_history(session_id)

        history_text = ""

        for msg in history.messages:
            role = "User" if msg.type == "human" else "Assistant"
            history_text += f"{role}: {msg.content}\n"

        # Retrieve relevant documents
        docs = self.retriever.hybrid_search(question)

        # Build context
        context = "\n\n".join(
            doc.page_content
            for doc in docs
        )

        # Create prompt
        prompt = f"""
Previous Conversation:
{history_text}

----------------------------------------

Relevant Documentation:
{context}

----------------------------------------

Current Question:
{question}

Answer:
"""

        # Generate response
        answer = generate_code(prompt)

        # Save conversation
        history.add_user_message(question)
        history.add_ai_message(answer)

        return answer

    def stream_ask(self, question: str):

        # Get chat history
        session_id = "default"
        history = get_chat_history(session_id)

        history_text = ""

        for msg in history.messages:
            role = "User" if msg.type == "human" else "Assistant"
            history_text += f"{role}: {msg.content}\n"

        # Retrieve relevant documents
        docs = self.retriever.hybrid_search(question)

        # Build context
        context = "\n\n".join(
            doc.page_content
            for doc in docs
        )

        # Create prompt
        prompt = f"""
Previous Conversation:
{history_text}

----------------------------------------

Relevant Documentation:
{context}

----------------------------------------

Current Question:
{question}

Answer:
"""

        full_answer = ""

        for token in stream_generate_code(prompt):
            full_answer += token
            yield token

        # Save conversation after streaming finishes
        history.add_user_message(question)
        history.add_ai_message(full_answer)