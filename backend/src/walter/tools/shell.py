"""
Walter AI — Shell / Terminal Tool
Covers: run command (PowerShell, cmd, Git Bash, WSL).
Implements safety filters and approval tracking.
"""

import subprocess
import sys
import os
from typing import Optional

# Commands that always require human approval
DANGEROUS_PATTERNS = [
    "rm -rf", "del /f", "format ", "mkfs", "dd if=",
    ":(){:|:&};:", "shutdown", "reboot", "taskkill /f",
    "reg delete", "Remove-Item -Recurse -Force",
]

def _is_dangerous(command: str) -> bool:
    lower = command.lower()
    return any(pat.lower() in lower for pat in DANGEROUS_PATTERNS)


def run_command(
    command: str,
    shell_type: str = "auto",
    cwd: Optional[str] = None,
    timeout: int = 60,
) -> str:
    """Execute a shell command and return its output.

    Args:
        command: The command to run.
        shell_type: Shell to use — auto, powershell, cmd, bash. Defaults to auto.
        cwd: Working directory for the command.
        timeout: Timeout in seconds.

    Returns:
        Combined stdout/stderr output, or an error message.
    """
    if _is_dangerous(command):
        return (
            f"BLOCKED — Potentially destructive command detected.\n"
            f"Command: {command}\n"
            "Walter requires explicit user approval before running this."
        )

    try:
        if shell_type == "auto":
            if sys.platform == "win32":
                shell_type = "powershell"
            else:
                shell_type = "bash"

        if shell_type == "powershell":
            full_cmd = ["powershell", "-NonInteractive", "-Command", command]
        elif shell_type == "cmd":
            full_cmd = ["cmd", "/c", command]
        elif shell_type == "bash":
            full_cmd = ["bash", "-c", command]
        else:
            full_cmd = command

        result = subprocess.run(
            full_cmd,
            capture_output=True,
            text=True,
            cwd=cwd,
            timeout=timeout,
        )
        output = result.stdout.strip()
        errors = result.stderr.strip()

        if result.returncode != 0:
            return f"Exit {result.returncode}\n{errors or output}"

        return output or "(command completed with no output)"

    except subprocess.TimeoutExpired:
        return f"Error: Command timed out after {timeout}s — {command}"
    except FileNotFoundError as e:
        return f"Error: Shell not found — {e}"
    except Exception as e:
        return f"Error running command: {e}"


def run_powershell(command: str, cwd: Optional[str] = None) -> str:
    """Execute a PowerShell command.

    Args:
        command: PowerShell command or script snippet.
        cwd: Working directory.

    Returns:
        Command output.
    """
    return run_command(command, shell_type="powershell", cwd=cwd)


def run_git(args: str, cwd: Optional[str] = None) -> str:
    """Execute a git sub-command.

    Args:
        args: Git arguments (e.g. 'status', 'log --oneline -10').
        cwd: Repository root.

    Returns:
        Git output.
    """
    return run_command(f"git {args}", shell_type="auto", cwd=cwd)
