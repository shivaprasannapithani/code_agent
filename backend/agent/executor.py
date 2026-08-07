from agent.llm_planner import LLMPlanner

from rag.pipeline import RAGPipeline
from services.llm_service import generate_code


class AgentExecutor:

    def __init__(self):

        self.planner = LLMPlanner()
        self.pipeline = RAGPipeline()

    def run(self, query: str):

        plan = self.planner.create_plan(query)

        tool = plan["tool"]

        print("\n========== AGENT ==========")
        print(f"Selected Tool : {tool}")
        print(f"Reason        : {plan['reason']}")
        print("===========================\n")

        if tool == "rag":

            answer = self.pipeline.ask(query)

        elif tool == "code":

            answer = generate_code(query)

        else:

            answer = generate_code(query)

        return {
            "tool": tool,
            "reason": plan["reason"],
            "response": answer
        }