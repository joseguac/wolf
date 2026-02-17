"""
Custom tools for the Wolf agent.

Each tool is a class that extends smolagents.Tool.
The agent decides when to call these based on the user's request.
"""

import subprocess
import datetime
import os
from smolagents import Tool


class ShellCommandTool(Tool):
    name = "shell_command"
    description = "Runs a shell command on the local machine and returns the output. Use this for system tasks like listing files, checking disk space, or running scripts."
    inputs = {
        "command": {
            "type": "string",
            "description": "The shell command to execute.",
        }
    }
    output_type = "string"

    def forward(self, command: str) -> str:
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30,
            )
            output = result.stdout.strip()
            if result.returncode != 0:
                error = result.stderr.strip()
                return f"[exit code {result.returncode}]\n{error}\n{output}".strip()
            return output if output else "(no output)"
        except subprocess.TimeoutExpired:
            return "Error: command timed out after 30 seconds."


class ReadFileTool(Tool):
    name = "read_file"
    description = "Reads the contents of a file and returns it as text."
    inputs = {
        "path": {
            "type": "string",
            "description": "The absolute or relative path to the file to read.",
        }
    }
    output_type = "string"

    def forward(self, path: str) -> str:
        path = os.path.expanduser(path)
        try:
            with open(path, "r") as f:
                return f.read()
        except FileNotFoundError:
            return f"Error: file not found: {path}"
        except Exception as e:
            return f"Error reading file: {e}"


class WriteFileTool(Tool):
    name = "write_file"
    description = "Writes text content to a file. Creates the file if it doesn't exist, overwrites if it does."
    inputs = {
        "path": {
            "type": "string",
            "description": "The absolute or relative path to the file to write.",
        },
        "content": {
            "type": "string",
            "description": "The text content to write to the file.",
        },
    }
    output_type = "string"

    def forward(self, path: str, content: str) -> str:
        path = os.path.expanduser(path)
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True) if os.path.dirname(path) else None
            with open(path, "w") as f:
                f.write(content)
            return f"Successfully wrote to {path}"
        except Exception as e:
            return f"Error writing file: {e}"


class ListDirectoryTool(Tool):
    name = "list_directory"
    description = "Lists the contents of a directory with file sizes and types."
    inputs = {
        "path": {
            "type": "string",
            "description": "The directory path to list. Defaults to current directory.",
            "nullable": True,
        }
    }
    output_type = "string"

    def forward(self, path: str = ".") -> str:
        path = os.path.expanduser(path or ".")
        try:
            entries = []
            for entry in sorted(os.listdir(path)):
                full_path = os.path.join(path, entry)
                if os.path.isdir(full_path):
                    entries.append(f"  [DIR]  {entry}/")
                else:
                    size = os.path.getsize(full_path)
                    entries.append(f"  {size:>8} B  {entry}")
            return "\n".join(entries) if entries else "(empty directory)"
        except FileNotFoundError:
            return f"Error: directory not found: {path}"
        except Exception as e:
            return f"Error: {e}"


class CurrentDateTimeTool(Tool):
    name = "current_datetime"
    description = "Returns the current date and time."
    inputs = {}
    output_type = "string"

    def forward(self) -> str:
        now = datetime.datetime.now()
        return now.strftime("%A, %B %d, %Y at %I:%M:%S %p")
