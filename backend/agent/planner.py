from dataclasses import dataclass

from agent.tools import Tool


@dataclass
class Plan:
    tool: Tool
    reason: str


class Planner:

    def create_plan(self, query: str) -> Plan:

        q = query.lower()

        github_keywords = [
            "github",
            "repo",
            "repository",
            "project",
            "codebase",
            "folder",
            "architecture",
            "structure"
        ]

        code_keywords = [
            "write",
            "generate",
            "create",
            "implement",
            "build",
            "code",
            "python",
            "java",
            "react",
            "fastapi",
            "spring",
            "node",
            "javascript"
        ]

        rag_keywords = [
            "document",
            "pdf",
            "uploaded",
            "explain",
            "summarize",
            "what is",
            "tell me about",
            "describe"
        ]

        if any(word in q for word in github_keywords):
            return Plan(
                tool=Tool.GITHUB,
                reason="Repository related query."
            )

        if any(word in q for word in code_keywords):
            return Plan(
                tool=Tool.CODE,
                reason="Code generation query."
            )

        if any(word in q for word in rag_keywords):
            return Plan(
                tool=Tool.RAG,
                reason="Document retrieval query."
            )

        return Plan(
            tool=Tool.GENERAL,
            reason="General conversation."
        )