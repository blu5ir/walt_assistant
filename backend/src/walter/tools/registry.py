"""
Walter AI — Tool Registry
Central registry that maps tool names to callable functions.
Agents use this to discover, validate, and execute tools.
"""

from typing import Dict, Callable, List, Optional

from .file_ops import (
    read_file, write_file, edit_file,
    list_files, glob_files, search_files,
    delete_file, get_directory_tree,
)
from .shell import run_command, run_powershell, run_git
from .web_search import web_search, web_fetch
from .git_ops import (
    git_status, git_log, git_diff,
    git_add, git_commit, git_branch, git_stash,
)

# System control tools are Windows-only; fail gracefully on other OS
try:
    from .system_control import (
        open_application, close_application,
        take_screenshot, set_volume,
        get_system_info, clipboard_read, clipboard_write,
        open_url,
    )
    _HAS_SYSTEM_CONTROL = True
except ImportError:
    _HAS_SYSTEM_CONTROL = False


# ── Master Tool Map ──────────────────────────────────────────────────────

TOOL_MAP: Dict[str, Callable] = {
    # File operations
    "read_file": read_file,
    "write_file": write_file,
    "edit_file": edit_file,
    "list_files": list_files,
    "glob_files": glob_files,
    "search_files": search_files,
    "delete_file": delete_file,
    "get_directory_tree": get_directory_tree,

    # Shell / Terminal
    "run_command": run_command,
    "run_powershell": run_powershell,
    "run_git": run_git,

    # Web
    "web_search": web_search,
    "web_fetch": web_fetch,

    # Git
    "git_status": git_status,
    "git_log": git_log,
    "git_diff": git_diff,
    "git_add": git_add,
    "git_commit": git_commit,
    "git_branch": git_branch,
    "git_stash": git_stash,
}

# Add Windows system control tools if available
if _HAS_SYSTEM_CONTROL:
    TOOL_MAP.update({
        "open_application": open_application,
        "close_application": close_application,
        "take_screenshot": take_screenshot,
        "set_volume": set_volume,
        "get_system_info": get_system_info,
        "clipboard_read": clipboard_read,
        "clipboard_write": clipboard_write,
        "open_url": open_url,
    })


# ── Tool Categories ──────────────────────────────────────────────────────

TOOL_CATEGORIES: Dict[str, List[str]] = {
    "file": ["read_file", "write_file", "edit_file", "list_files", "glob_files",
             "search_files", "delete_file", "get_directory_tree"],
    "shell": ["run_command", "run_powershell", "run_git"],
    "web": ["web_search", "web_fetch"],
    "git": ["git_status", "git_log", "git_diff", "git_add", "git_commit",
            "git_branch", "git_stash"],
    "system": ["open_application", "close_application", "take_screenshot",
               "set_volume", "get_system_info", "clipboard_read",
               "clipboard_write", "open_url"],
}

# Tools that require user confirmation before execution
CONFIRM_REQUIRED = {
    "delete_file", "write_file", "run_command", "run_powershell",
    "git_commit", "close_application", "set_volume",
}


def get_tools_for_agent(agent_name: str) -> Dict[str, Callable]:
    """Return the subset of tools allocated to a specific agent type.

    Args:
        agent_name: The agent requesting tools (e.g. 'CodingAgent', 'FileAgent').

    Returns:
        A dict of {tool_name: callable} for that agent.
    """
    AGENT_TOOL_SETS: Dict[str, List[str]] = {
        "PlannerAgent": list(TOOL_MAP.keys()),  # Planner can access everything
        "CodingAgent": ["read_file", "write_file", "edit_file", "list_files",
                         "glob_files", "search_files", "get_directory_tree",
                         "run_command", "git_status", "git_diff", "git_log",
                         "git_add", "git_commit", "git_branch", "git_stash"],
        "FileAgent": ["read_file", "write_file", "edit_file", "list_files",
                       "glob_files", "search_files", "delete_file", "get_directory_tree"],
        "TerminalAgent": ["run_command", "run_powershell", "run_git"],
        "BrowserAgent": ["web_search", "web_fetch", "open_url"],
        "VisionAgent": ["take_screenshot", "read_file"],
        "MemoryAgent": [],  # Memory tools will be in memory/ module
    }

    allowed_names = AGENT_TOOL_SETS.get(agent_name, [])
    return {name: TOOL_MAP[name] for name in allowed_names if name in TOOL_MAP}


def list_all_tools() -> List[str]:
    """Return the names of all registered tools."""
    return sorted(TOOL_MAP.keys())
