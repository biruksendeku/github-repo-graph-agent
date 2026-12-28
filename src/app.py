from smolagents import CodeAgent, LiteLLMModel
from .tools import fetch_contributors, search_tool

model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5:1.5b", api_base="http://localhost:11434"
)

agent = CodeAgent(
    tools=[search_tool, fetch_contributors],
    model=model,
)
