"""Core tools for Walter AI agents."""
from typing import List
import subprocess
import os
import shutil

class FileTools:
    """Operations for file system interaction."""
    @staticmethod
    def read(path: str) -> str:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"Error reading file: {e}"

    @staticmethod
    def write(path: str, content: str) -> str:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"File {path} written successfully."
        except Exception as e:
            return f"Error writing file: {e}"

class TerminalTools:
    """Operations for OS command execution."""
    @staticmethod
    def execute(command: str) -> str:
        try:
            # Note: For production Walter, need robust safety filters here
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
            return result.stdout if result.stdout else result.stderr
        except Exception as e:
            return f"Error executing command: {e}"
