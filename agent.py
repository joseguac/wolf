"""
Wolf Agent - Local agentic AI powered by Ollama + smolagents.

Usage:
    source .venv/bin/activate
    python agent.py

Make sure Ollama is running (ollama serve) and you've pulled a model.
"""

from smolagents import CodeAgent, LiteLLMModel
from tools import (
    ShellCommandTool,
    ReadFileTool,
    WriteFileTool,
    ListDirectoryTool,
    CurrentDateTimeTool,
)

MODEL_ID = "ollama/qwen2.5:14b"
OLLAMA_BASE_URL = "http://localhost:11434"


def create_agent() -> CodeAgent:
    model = LiteLLMModel(
        model_id=MODEL_ID,
        api_base=OLLAMA_BASE_URL,
    )

    tools = [
        ShellCommandTool(),
        ReadFileTool(),
        WriteFileTool(),
        ListDirectoryTool(),
        CurrentDateTimeTool(),
    ]

    agent = CodeAgent(
        tools=tools,
        model=model,
        max_steps=10,
        verbosity_level=1,
    )

    return agent


def main():
    print("=" * 60)
    print("  Wolf Agent")
    print(f"  Model: {MODEL_ID}")
    print(f"  Ollama: {OLLAMA_BASE_URL}")
    print("=" * 60)
    print()
    print("Type your task and press Enter. Type 'quit' to exit.")
    print()

    agent = create_agent()

    while True:
        try:
            user_input = input("wolf> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break

        try:
            result = agent.run(user_input)
            print(f"\n--- Result ---\n{result}\n")
        except Exception as e:
            print(f"\n--- Error ---\n{e}\n")


if __name__ == "__main__":
    main()
