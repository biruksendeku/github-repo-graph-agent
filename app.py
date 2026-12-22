from smolagents import CodeAgent, LiteLLMModel, DuckDuckGoSearchTool


class BadRequestError(Exception):
    pass


model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5:1.5b", api_base="http://localhost:11434"
)

agent = CodeAgent(tools=[DuckDuckGoSearchTool()], model=model)

try:
    result = agent.run("Fetch the repo and generate a graph")

except BadRequestError as err:
    print(f"Bad Request Error: {err}")

except Exception as err:
    print(f"Unexpected Error: {err}")

else:
    print(f"Success: {result}")
