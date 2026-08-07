from langchain_core.chat_history import InMemoryChatMessageHistory

# Global in-memory store
store = {}


def get_chat_history(session_id: str):
    """
    Returns the chat history for a given session.
    Creates a new history if it doesn't exist.
    """
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()

    return store[session_id]