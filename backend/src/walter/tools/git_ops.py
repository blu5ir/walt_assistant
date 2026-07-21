"""
Walter AI — Git Operations Tool
Covers: status, log, diff, add, commit, branch, stash.
"""

from .shell import run_command
from typing import Optional


def git_status(cwd: Optional[str] = None) -> str:
    """Get git status of the current repository.

    Args:
        cwd: Repository root directory.

    Returns:
        Git status output.
    """
    return run_command("git status --porcelain -b", cwd=cwd)


def git_log(count: int = 10, cwd: Optional[str] = None) -> str:
    """Show recent git commit log.

    Args:
        count: Number of commits to show.
        cwd: Repository root.

    Returns:
        Git log output.
    """
    return run_command(f"git log --oneline --graph -n {count}", cwd=cwd)


def git_diff(staged: bool = False, file: Optional[str] = None, cwd: Optional[str] = None) -> str:
    """Show git diff.

    Args:
        staged: If True, show staged changes.
        file: Optional specific file to diff.
        cwd: Repository root.

    Returns:
        Diff output.
    """
    cmd = "git diff"
    if staged:
        cmd += " --cached"
    if file:
        cmd += f" -- {file}"
    return run_command(cmd, cwd=cwd)


def git_add(files: str = ".", cwd: Optional[str] = None) -> str:
    """Stage files for commit.

    Args:
        files: File paths (space-separated) or '.' for all.
        cwd: Repository root.

    Returns:
        Confirmation.
    """
    return run_command(f"git add {files}", cwd=cwd)


def git_commit(message: str, cwd: Optional[str] = None) -> str:
    """Commit staged changes.

    Args:
        message: Commit message.
        cwd: Repository root.

    Returns:
        Commit output.
    """
    return run_command(f'git commit -m "{message}"', cwd=cwd)


def git_branch(name: Optional[str] = None, create: bool = False, switch: bool = False, cwd: Optional[str] = None) -> str:
    """List, create, or switch branches.

    Args:
        name: Branch name (for create/switch operations).
        create: If True, create a new branch.
        switch: If True, switch to the named branch.
        cwd: Repository root.

    Returns:
        Branch output.
    """
    if create and name:
        return run_command(f"git checkout -b {name}", cwd=cwd)
    elif switch and name:
        return run_command(f"git checkout {name}", cwd=cwd)
    return run_command("git branch -a", cwd=cwd)


def git_stash(action: str = "push", cwd: Optional[str] = None) -> str:
    """Manage the git stash.

    Args:
        action: push, pop, list, or drop.
        cwd: Repository root.

    Returns:
        Stash output.
    """
    return run_command(f"git stash {action}", cwd=cwd)
