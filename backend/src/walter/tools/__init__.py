"""Walter AI Tools Package."""
from .registry import TOOL_MAP, TOOL_CATEGORIES, CONFIRM_REQUIRED, get_tools_for_agent, list_all_tools
from .file_ops import read_file, write_file, edit_file, list_files, glob_files, search_files, delete_file, get_directory_tree
from .shell import run_command, run_powershell, run_git
from .web_search import web_search, web_fetch
from .git_ops import git_status, git_log, git_diff, git_add, git_commit, git_branch, git_stash

__all__ = [
    "TOOL_MAP", "TOOL_CATEGORIES", "CONFIRM_REQUIRED",
    "get_tools_for_agent", "list_all_tools",
    "read_file", "write_file", "edit_file", "list_files",
    "glob_files", "search_files", "delete_file", "get_directory_tree",
    "run_command", "run_powershell", "run_git",
    "web_search", "web_fetch",
    "git_status", "git_log", "git_diff", "git_add",
    "git_commit", "git_branch", "git_stash",
]
