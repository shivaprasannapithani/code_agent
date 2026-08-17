from typing import TypedDict

from langgraph.graph import StateGraph, END

from agent.llm_planner import LLMPlanner
from rag.pipeline import RAGPipeline
from services.llm_service import (
    generate_code,
    stream_generate_code,
)


class AgentState(TypedDict):
    query: str
    tool: str
    reason: str
    context: str
    response: str


class AICodeAgent:

    def __init__(self):

        self.planner = LLMPlanner()
        self.rag_pipeline = RAGPipeline()

        self.graph = self._build_graph()

    # =================================
    # Planner Node
    # =================================

    def planner_node(self, state: AgentState):

        plan = self.planner.create_plan(
            state["query"]
        )

        return {
            "tool": plan["tool"],
            "reason": plan["reason"],
        }

    # =================================
    # RAG Node
    # =================================

    def rag_node(self, state: AgentState):

        response = self.rag_pipeline.ask(
            state["query"],
            source_type="document",
        )

        return {
            "response": response,
        }

    # =================================
    # Code Generation Node
    # =================================

    def code_node(self, state: AgentState):

        if state.get("context"):

            prompt = f"""
You are an expert software engineer.

Use the following context to answer the user's request.

--------------------------------
Context
--------------------------------

{state["context"]}

--------------------------------
User Request
--------------------------------

{state["query"]}

--------------------------------

Instructions:

1. Use the provided context.
2. Give a clear and technically accurate answer.
3. Do not invent files, functions, or implementations.
4. If the context does not contain enough information,
   clearly state that.
"""

        else:

            prompt = state["query"]

        response = generate_code(prompt)

        return {
            "response": response,
        }

    # =================================
    # GitHub Retrieval Node
    # =================================

    def github_node(self, state: AgentState):

        docs = self.rag_pipeline.retriever.hybrid_search(
            state["query"],
            source_type="github",
        )

        context = "\n\n".join(
            doc.page_content
            for doc in docs
        )

        return {
            "context": context,
        }

    # =================================
    # General Node
    # =================================

    def general_node(self, state: AgentState):

        response = generate_code(
            state["query"]
        )

        return {
            "response": response,
        }

    # =================================
    # Router
    # =================================

    def route(self, state: AgentState):

        tool = state["tool"]

        if tool == "rag":
            return "rag"

        if tool == "code":
            return "code"

        if tool == "github":
            return "github"

        return "general"

    # =================================
    # Build LangGraph
    # =================================

    def _build_graph(self):

        graph = StateGraph(AgentState)

        # -----------------------------
        # Nodes
        # -----------------------------

        graph.add_node(
            "planner",
            self.planner_node,
        )

        graph.add_node(
            "rag",
            self.rag_node,
        )

        graph.add_node(
            "code",
            self.code_node,
        )

        graph.add_node(
            "github",
            self.github_node,
        )

        graph.add_node(
            "general",
            self.general_node,
        )

        # -----------------------------
        # Entry Point
        # -----------------------------

        graph.set_entry_point(
            "planner"
        )

        # -----------------------------
        # Planner → Tool
        # -----------------------------

        graph.add_conditional_edges(
            "planner",
            self.route,
            {
                "rag": "rag",
                "code": "code",
                "github": "github",
                "general": "general",
            },
        )

        # -----------------------------
        # RAG → END
        # -----------------------------

        graph.add_edge(
            "rag",
            END,
        )

        # -----------------------------
        # Code → END
        # -----------------------------

        graph.add_edge(
            "code",
            END,
        )

        # -----------------------------
        # GitHub → Code
        # -----------------------------

        graph.add_edge(
            "github",
            "code",
        )

        # -----------------------------
        # General → END
        # -----------------------------

        graph.add_edge(
            "general",
            END,
        )

        return graph.compile()

    # =================================
    # Normal Execution
    # =================================

    def run(self, query: str):

        initial_state: AgentState = {
            "query": query,
            "tool": "",
            "reason": "",
            "context": "",
            "response": "",
        }

        result = self.graph.invoke(
            initial_state
        )

        print(
            "\n========== LANGGRAPH =========="
        )

        print(
            f"Tool   : {result['tool']}"
        )

        print(
            f"Reason : {result['reason']}"
        )

        print(
            "===============================\n"
        )

        return {
            "tool": result["tool"],
            "reason": result["reason"],
            "response": result["response"],
        }

    # =================================
    # Streaming Execution
    # =================================

    def stream(self, query: str):

        initial_state: AgentState = {
            "query": query,
            "tool": "",
            "reason": "",
            "context": "",
            "response": "",
        }

        # Execute LangGraph
        result = self.graph.invoke(
            initial_state
        )

        # Stream final response
        for token in stream_generate_code(
            result["response"]
        ):
            yield token