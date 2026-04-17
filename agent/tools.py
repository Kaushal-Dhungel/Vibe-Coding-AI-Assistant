import pathlib
import subprocess
from typing import Tuple

from langchain_core.tools import tool

PROJECT_ROOT = pathlib.Path.cwd() / "output-code"


def safe_path_for_project(path: str) -> pathlib.Path:
    root = PROJECT_ROOT.resolve()

    raw = pathlib.Path(path)

    # If model passes an absolute path inside PROJECT_ROOT, allow it
    if raw.is_absolute():
        p = raw.resolve()
    else:
        # Normalize common bad patterns from LLMs
        path_str = str(raw).strip()

        if path_str.startswith("./"):
            path_str = path_str[2:]

        if path_str.startswith("output-code/"):
            path_str = path_str[len("output-code/"):]

        p = (root / path_str).resolve()

    # Ensure final path stays inside project root
    if p != root and root not in p.parents:
        raise ValueError(f"Attempt to write outside project root: {path}")

    return p

@tool
def write_file(path: str, content: str) -> str:
    """Writes content to a file at the specified path within the project root."""
    p = safe_path_for_project(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)
    return f"WROTE:{p}"


@tool
def read_file(path: str) -> str:
    """Reads content from a file at the specified path within the project root."""
    p = safe_path_for_project(path)
    if not p.exists():
        return ""
    with open(p, "r", encoding="utf-8") as f:
        return f.read()


@tool
def get_current_directory() -> str:
    """Returns the absolute project root for reference only. write_file/read_file must use relative paths."""
    return str(PROJECT_ROOT)


@tool
def list_files(directory: str = ".") -> str:
    """Lists all files in the specified directory within the project root."""
    p = safe_path_for_project(directory)
    if not p.is_dir():
        return f"ERROR: {p} is not a directory"
    files = [str(f.relative_to(PROJECT_ROOT)) for f in p.glob("**/*") if f.is_file()]
    return "\n".join(files) if files else "No files found."

@tool
def run_cmd(cmd: str, cwd: str = None, timeout: int = 30) -> Tuple[int, str, str]:
    """Runs a shell command in the specified directory and returns the result."""
    cwd_dir = safe_path_for_project(cwd) if cwd else PROJECT_ROOT
    res = subprocess.run(cmd, shell=True, cwd=str(cwd_dir), capture_output=True, text=True, timeout=timeout)
    return res.returncode, res.stdout, res.stderr


def init_project_root():
    PROJECT_ROOT.mkdir(parents=True, exist_ok=True)
    return str(PROJECT_ROOT)