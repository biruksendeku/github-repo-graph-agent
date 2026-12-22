# GitHub Repo Graph Agent

A small Python agent that uses a local Ollama model to fetch GitHub repository contributor data and generate a graph. The default example retrieves the top contributors for `huggingface/smolagents`.

## Features

- Uses an Ollama-hosted Qwen 2.5 model through LiteLLM
- Searches the web with DuckDuckGo
- Fetches repository contributors through the GitHub API
- Runs through the `smolagents` `CodeAgent`

## Project Structure

```text
github-repo-graph-agent/
|-- run_agent.py
|-- src/
|   |-- app.py
|   |-- tools.py
|   `-- errors.py
`-- README.md
```

## Prerequisites

- Python 3.10 or newer
- [Ollama](https://ollama.com/)
- Internet access for GitHub and web search requests

Install and start the model used by the agent:

```powershell
ollama pull qwen2.5:1.5b
ollama serve
```

## Installation

From the project directory, create a virtual environment and install the required packages:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install smolagents litellm requests duckduckgo-search
```

## Usage

Run the example agent:

```powershell
python run_agent.py
```

The agent requests contributor data for `huggingface/smolagents`, then creates a bar graph of the contribution counts.

## Configuration

The model is configured in `src/app.py`:

```python
model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5:1.5b",
    api_base="http://localhost:11434",
)
```

To use another Ollama model, pull it and update `model_id`. The model must be available locally.

To analyze a different repository, update the task in `run_agent.py`:

```python
result = agent.run(
    "Fetch the top 10 contributors for 'owner/repository' "
    "and create a bar graph of their contributions."
)
```

## GitHub API

The contributor tool requests:

```text
https://api.github.com/repos/{owner}/{repository}/contributors
```

The GitHub API is unauthenticated in the current implementation, so it is subject to GitHub's unauthenticated request rate limits.

## License

No license is currently specified. Add a license file before publishing or distributing the project.
