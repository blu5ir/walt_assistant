"""
Walter AI — File Operations Tool
Covers: read, write, edit, list, glob, search, delete.
Mirrors Jarvis file_ops but adapted for Walter's permission model.
"""

import os
import glob as _glob
import shutil
from pathlib import Path
from typing import Optional


def read_file(path: str) -> str:
    """Read a file and return its contents.

    Args:
        path: Absolute or relative path to the file.

    Returns:
        File contents as a string, or an error message.
    """
    try:
        p = Path(path).expanduser().resolve()
        if not p.exists():
            return f"Error: File not found — {path}"
        if not p.is_file():
            return f"Error: Not a file — {path}"
        text = p.read_text(encoding="utf-8", errors="replace")
        lines = text.splitlines()
        numbered = "\n".join(f"{i+1}\t{l}" for i, l in enumerate(lines))
        return numbered
    except PermissionError:
        return f"Error: Permission denied — {path}"
    except Exception as e:
        return f"Error reading file: {e}"


def write_file(path: str, content: str) -> str:
    """Write content to a file, creating directories if needed.

    Args:
        path: Destination file path.
        content: Text to write.

    Returns:
        Success message or error.
    """
    try:
        p = Path(path).expanduser().resolve()
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        return f"Written {p} ({len(content)} chars)"
    except PermissionError:
        return f"Error: Permission denied — {path}"
    except Exception as e:
        return f"Error writing file: {e}"


def edit_file(path: str, old_string: str, new_string: str) -> str:
    """Replace the first occurrence of old_string with new_string in a file.

    Args:
        path: File to edit.
        old_string: Exact text to find.
        new_string: Text to replace it with.

    Returns:
        Success or error message.
    """
    try:
        p = Path(path).expanduser().resolve()
        if not p.exists():
            return f"Error: File not found — {path}"
        original = p.read_text(encoding="utf-8")
        if old_string not in original:
            return f"Error: Could not find the text to replace in {path}."
        updated = original.replace(old_string, new_string, 1)
        p.write_text(updated, encoding="utf-8")
        return f"Edited {path}"
    except Exception as e:
        return f"Error editing file: {e}"


def list_files(path: str = ".", pattern: str = "*") -> str:
    """List files in a directory, optionally filtered by glob pattern.

    Args:
        path: Directory to list. Defaults to current directory.
        pattern: Glob pattern to filter files.

    Returns:
        Newline-separated list of file paths.
    """
    try:
        p = Path(path).expanduser().resolve()
        matched = sorted(p.glob(pattern))
        if not matched:
            return f"No files found in {path} matching '{pattern}'"
        return "\n".join(str(f.relative_to(p)) for f in matched)
    except Exception as e:
        return f"Error listing files: {e}"


def glob_files(pattern: str, path: str = ".") -> str:
    """Recursive glob search for files matching a pattern.

    Args:
        pattern: Glob pattern (e.g. **/*.py).
        path: Root directory for the search.

    Returns:
        Newline-separated list of matching file paths.
    """
    try:
        root = Path(path).expanduser().resolve()
        matches = sorted(root.rglob(pattern))
        if not matches:
            return f"No files matched pattern '{pattern}' under {path}"
        return "\n".join(str(m) for m in matches)
    except Exception as e:
        return f"Error in glob: {e}"


def search_files(query: str, path: str = ".", file_type: str = "") -> str:
    """Search for a query string inside files.

    Args:
        query: String or regex pattern to search for.
        path: Directory to search in.
        file_type: File extension to limit search (e.g. py, txt).

    Returns:
        Matching lines with file and line number.
    """
    import re
    try:
        root = Path(path).expanduser().resolve()
        pattern = f"**/*.{file_type}" if file_type else "**/*"
        results = []
        for fp in root.rglob(pattern.replace("**/*.", "**/*.") if file_type else "*"):
            if not fp.is_file():
                continue
            try:
                for i, line in enumerate(fp.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                    if re.search(query, line):
                        results.append(f"{fp}:{i}: {line.strip()}")
            except Exception:
                pass
        if not results:
            return f"No matches for '{query}' in {path}"
        return "\n".join(results[:100])  # cap at 100 results
    except Exception as e:
        return f"Error searching files: {e}"


def delete_file(path: str) -> str:
    """Delete a file. Requires confirmation upstream via Walter's permission system.

    Args:
        path: File to delete.

    Returns:
        Success or error message.
    """
    try:
        p = Path(path).expanduser().resolve()
        if not p.exists():
            return f"Error: Not found — {path}"
        if p.is_dir():
            shutil.rmtree(p)
            return f"Deleted directory: {path}"
        p.unlink()
        return f"Deleted: {path}"
    except PermissionError:
        return f"Error: Permission denied — {path}"
    except Exception as e:
        return f"Error deleting: {e}"


def get_directory_tree(path: str = ".", depth: int = 2) -> str:
    """Return a tree view of the directory structure.

    Args:
        path: Root directory.
        depth: How many levels deep to traverse.

    Returns:
        ASCII tree string.
    """
    def _tree(p: Path, prefix: str, current_depth: int) -> list:
        if current_depth > depth:
            return []
        lines = []
        try:
            children = sorted(p.iterdir(), key=lambda x: (x.is_file(), x.name))
        except PermissionError:
            return []
        for i, child in enumerate(children):
            connector = "└── " if i == len(children) - 1 else "├── "
            lines.append(prefix + connector + child.name)
            if child.is_dir() and current_depth < depth:
                extension = "    " if i == len(children) - 1 else "│   "
                lines.extend(_tree(child, prefix + extension, current_depth + 1))
        return lines

    try:
        root = Path(path).expanduser().resolve()
        result = [str(root)]
        result.extend(_tree(root, "", 1))
        return "\n".join(result)
    except Exception as e:
        return f"Error generating tree: {e}"
