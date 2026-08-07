from enum import Enum


class Tool(str, Enum):
    RAG = "rag"
    CODE = "code"
    GITHUB = "github"
    GENERAL = "general"