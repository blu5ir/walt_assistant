"""
WALTER AI — One-Shot Launcher
Boots the FastAPI backend server and Electron desktop UI concurrently.
"""

import subprocess
import sys
import time
import os
from pathlib import Path

ROOT_DIR = Path(__file__).parent.resolve()
BACKEND_DIR = ROOT_DIR / "backend"
FRONTEND_DIR = ROOT_DIR / "frontend"

def start_backend():
    print("[Walter Launcher] Starting FastAPI backend on http://localhost:7778...")
    env = os.environ.copy()
    env["PYTHONPATH"] = str(BACKEND_DIR / "src")
    return subprocess.Popen(
        [sys.executable, "-m", "walter.api.main"],
        cwd=BACKEND_DIR,
        env=env,
    )

def start_frontend():
    print("[Walter Launcher] Starting Electron frontend...")
    npm_cmd = "npm.cmd" if sys.platform == "win32" else "npm"
    return subprocess.Popen(
        [npm_cmd, "start"],
        cwd=FRONTEND_DIR,
    )

def main():
    print("=" * 60)
    print("      WALTER AI — AI Operating System Launcher")
    print("=" * 60)

    backend_proc = None
    frontend_proc = None

    try:
        backend_proc = start_backend()
        time.sleep(2)  # Give backend a moment to boot

        frontend_proc = start_frontend()

        print("[Walter Launcher] Both processes active. Press Ctrl+C to stop.\n")
        backend_proc.wait()
    except KeyboardInterrupt:
        print("\n[Walter Launcher] Shutting down Walter AI...")
    finally:
        if frontend_proc and frontend_proc.poll() is None:
            frontend_proc.terminate()
        if backend_proc and backend_proc.poll() is None:
            backend_proc.terminate()
        print("[Walter Launcher] Shutdown complete.")

if __name__ == "__main__":
    main()
