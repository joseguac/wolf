# Wolf Agent

Local agentic AI powered by [Ollama](https://ollama.com) + [smolagents](https://github.com/huggingface/smolagents).

## Prerequisites

- Python 3.10+
- Ollama installed and running

## Setup

```bash
# Pull a model (do this once)
ollama pull qwen2.5:14b

# Activate the virtual environment
source .venv/bin/activate
```

## Usage

Make sure Ollama is running:

```bash
ollama serve
```

Then in another terminal:

```bash
source .venv/bin/activate
python agent.py
```

You'll get an interactive prompt where you can give the agent tasks:

```
wolf> list all python files in my home directory
wolf> what time is it?
wolf> read ~/.bashrc and summarize it
wolf> create a hello world script at /tmp/hello.py
```

Type `quit` to exit.

## Configuration

Edit the top of `agent.py` to change:

- `MODEL_ID` — the Ollama model to use (e.g. `ollama/qwen2.5:14b`, `ollama/llama3.1:8b`)
- `OLLAMA_BASE_URL` — Ollama server address (default `http://localhost:11434`)

## Built-in Tools

| Tool | Description |
|------|-------------|
| `shell_command` | Run shell commands |
| `read_file` | Read file contents |
| `write_file` | Write text to files |
| `list_directory` | List directory contents |
| `current_datetime` | Get current date/time |

## Adding Custom Tools

Add new tools in `tools.py` by extending `smolagents.Tool`:

```python
from smolagents import Tool

class MyTool(Tool):
    name = "my_tool"
    description = "What this tool does — the agent reads this to decide when to use it."
    inputs = {
        "param_name": {
            "type": "string",
            "description": "What this parameter is for.",
        }
    }
    output_type = "string"

    def forward(self, param_name: str) -> str:
        # Your tool logic here
        return "result"
```

Then register it in `agent.py` by adding it to the `tools` list.
