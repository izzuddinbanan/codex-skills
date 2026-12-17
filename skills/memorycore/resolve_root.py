"""Resolve a MemoryCore directory without creating or reading private data."""
import os
from pathlib import Path


def configured_path(value):
    path = Path(value).expanduser()
    if os.name != "nt" and len(value) >= 3 and value[1:3] in (":/", ":\\"):
        if not Path("/proc/sys/fs/binfmt_misc/WSLInterop").exists() and not os.getenv("WSL_DISTRO_NAME"):
            raise ValueError("Use a native MemoryCore path on this platform")
        rest = value[3:].replace("\\", "/")
        path = Path("/mnt") / value[0].lower() / rest
    if not path.is_absolute():
        raise ValueError("Use an absolute path for the MemoryCore root")
    return path


def resolve_root():
    override = os.getenv("MEMORYCORE_ROOT")
    if override:
        return configured_path(override).resolve()

    # The installed skill can be reached through a WSL compatibility symlink.
    installation = Path(__file__).resolve().parents[2]
    if installation.name == ".codex":
        return installation / "memorycore"
    codex_home = os.getenv("CODEX_HOME")
    return (configured_path(codex_home) if codex_home else Path.home() / ".codex") / "memorycore"


if __name__ == "__main__":
    print(resolve_root())
