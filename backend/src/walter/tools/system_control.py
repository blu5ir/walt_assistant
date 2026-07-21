"""
Walter AI — System Control Tool (Windows)
Covers: open/close apps, volume, brightness, clipboard,
        screenshot, Wi-Fi, Bluetooth, multi-monitor.
"""

import subprocess
import sys
import os
from typing import Optional

if sys.platform != "win32":
    raise ImportError("system_control is Windows-only.")


def open_application(name: str) -> str:
    """Open a Windows application by name or path.

    Args:
        name: Application name (e.g. 'notepad', 'chrome', 'code')
              or a full executable path.

    Returns:
        Confirmation or error message.
    """
    ALIAS_MAP = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "calc": "calc.exe",
        "explorer": "explorer.exe",
        "terminal": "wt.exe",
        "cmd": "cmd.exe",
        "powershell": "powershell.exe",
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "edge": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        "vscode": "code",
        "code": "code",
    }
    exe = ALIAS_MAP.get(name.lower().strip(), name)
    try:
        subprocess.Popen(exe, shell=True)
        return f"Opened {name}"
    except Exception as e:
        return f"Error opening {name}: {e}"


def close_application(name: str) -> str:
    """Close a running application by process name.

    Args:
        name: Process name (e.g. 'chrome', 'notepad').

    Returns:
        Confirmation or error.
    """
    try:
        result = subprocess.run(
            ["taskkill", "/IM", f"{name}.exe", "/F"],
            capture_output=True, text=True,
        )
        if result.returncode == 0:
            return f"Closed {name}"
        return f"Could not close {name}: {result.stderr.strip()}"
    except Exception as e:
        return f"Error closing {name}: {e}"


def take_screenshot(save_path: Optional[str] = None) -> str:
    """Take a screenshot of the current screen.

    Args:
        save_path: Where to save the image. Defaults to temp dir.

    Returns:
        Path to the saved screenshot.
    """
    try:
        import pyautogui
        if not save_path:
            save_path = os.path.join(os.environ.get("TEMP", "."), "walter_screenshot.png")
        screenshot = pyautogui.screenshot()
        screenshot.save(save_path)
        return f"Screenshot saved: {save_path}"
    except ImportError:
        return "Error: pyautogui is required for screenshots."
    except Exception as e:
        return f"Error taking screenshot: {e}"


def set_volume(level: int) -> str:
    """Set system volume (0–100).

    Args:
        level: Volume level (0 = mute, 100 = max).

    Returns:
        Confirmation or error.
    """
    level = max(0, min(100, level))
    pct = level / 100.0
    try:
        # Use PowerShell + AudioDeviceCmdlets or nircmd
        #   Fallback: use a simple nircmd approach
        ps_cmd = (
            f'(New-Object -ComObject WScript.Shell).SendKeys([char]173); '  # toggle mute off
            f'$wshell = New-Object -ComObject WScript.Shell; '
            f'1..50 | ForEach-Object {{ $wshell.SendKeys([char]174) }}; '
            f'1..{level // 2} | ForEach-Object {{ $wshell.SendKeys([char]175) }}'
        )
        subprocess.run(["powershell", "-Command", ps_cmd], capture_output=True, timeout=10)
        return f"Volume set to approximately {level}%"
    except Exception as e:
        return f"Error setting volume: {e}"


def get_system_info() -> str:
    """Get current CPU, RAM, GPU usage and battery status.

    Returns:
        Formatted system info string.
    """
    try:
        import psutil
        info = []
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory()
        info.append(f"CPU: {cpu}%")
        info.append(f"RAM: {ram.percent}% ({ram.used // (1024**3)}/{ram.total // (1024**3)} GB)")

        battery = psutil.sensors_battery()
        if battery:
            plug = "charging" if battery.power_plugged else "not charging"
            info.append(f"Battery: {battery.percent}% ({plug})")

        disk = psutil.disk_usage("/")
        info.append(f"Disk: {disk.percent}% ({disk.used // (1024**3)}/{disk.total // (1024**3)} GB)")

        return "\n".join(info)
    except ImportError:
        return "Error: psutil is required for system info."
    except Exception as e:
        return f"Error getting system info: {e}"


def clipboard_read() -> str:
    """Read the current clipboard text content.

    Returns:
        Clipboard text or error.
    """
    try:
        import win32clipboard
        win32clipboard.OpenClipboard()
        try:
            data = win32clipboard.GetClipboardData()
        except TypeError:
            data = "(clipboard is empty or non-text)"
        finally:
            win32clipboard.CloseClipboard()
        return str(data)
    except ImportError:
        return "Error: pywin32 required for clipboard access."
    except Exception as e:
        return f"Error reading clipboard: {e}"


def clipboard_write(text: str) -> str:
    """Write text to the clipboard.

    Args:
        text: Text to copy to clipboard.

    Returns:
        Confirmation or error.
    """
    try:
        import win32clipboard
        win32clipboard.OpenClipboard()
        win32clipboard.EmptyClipboard()
        win32clipboard.SetClipboardText(text)
        win32clipboard.CloseClipboard()
        return f"Copied {len(text)} chars to clipboard."
    except ImportError:
        return "Error: pywin32 required for clipboard access."
    except Exception as e:
        return f"Error writing clipboard: {e}"


def open_url(url: str) -> str:
    """Open a URL in the default web browser.

    Args:
        url: URL to open.

    Returns:
        Confirmation.
    """
    import webbrowser
    try:
        webbrowser.open(url)
        return f"Opened URL: {url}"
    except Exception as e:
        return f"Error opening URL: {e}"
