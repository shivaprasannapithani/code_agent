from agent.graph import AICodeAgent

agent = AICodeAgent()


result = agent.run(
    "Explain the fillMissing.py file"
)

print("\nTool:", result["tool"])
print("Reason:", result["reason"])
print("\nResponse:\n", result["response"])