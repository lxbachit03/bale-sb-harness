"""Open a Blender window that the Blender MCP server can reach.

Usage: python -I open_blender_mcp.py [file.blend]

Uses the separate Blender profile of the MCP install, so the normal Blender
settings stay as they are. Runs until the window closes: start it in the
background. Exit 2: something is missing. Exit 3: the port is already in use.
"""
import glob
import os
import socket
import subprocess
import sys
from pathlib import Path

HOME = Path(os.environ.get("BLENDER_MCP_HOME", Path.home() / ".blender-mcp" / "v1.0.3"))
PORT = int(os.environ.get("BLENDER_MCP_PORT", "9876"))


def find_blender():
    given = os.environ.get("BLENDER_PATH")
    if given:
        return given if Path(given).is_file() else None
    found = glob.glob("C:/Program Files/Blender Foundation/Blender */blender.exe")
    return max(found, key=lambda p: [int(n) for n in p.split("Blender ")[-1].split("/")[0].split("\\")[0].split(".")], default=None)


def main(args):
    blender, profile = find_blender(), HOME / "profile"
    if not blender:
        print("MISSING: Blender. Set BLENDER_PATH to blender.exe.")
        return 2
    if not (profile / "extensions" / "user_default" / "mcp").is_dir():
        print(f"MISSING: the MCP add-on in {profile}. See setup/README.md.")
        return 2
    if args and not Path(args[0]).is_file():
        print(f"MISSING: {args[0]}")
        return 2
    # A second Blender on the same port starts without an error on Windows and
    # then either window may answer, so refuse before opening one.
    with socket.socket() as probe:
        probe.settimeout(1)
        if probe.connect_ex(("127.0.0.1", PORT)) == 0:
            print(f"PORT IN USE: {PORT}. A Blender window already listens; use that one or close it.")
            return 3
    env = dict(os.environ, BLENDER_USER_RESOURCES=str(profile))
    print(f"OPENING: {blender} on port {PORT}", flush=True)
    return subprocess.call([blender, "--online-mode", *(str(Path(a).resolve()) for a in args[:1])], env=env)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
