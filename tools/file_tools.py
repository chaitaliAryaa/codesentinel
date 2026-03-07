from pathlib import Path

def read_file(filepath: str) -> str:
    """Read contents of a file."""
    try:
        return Path(filepath).read_text(encoding="utf-8")
    except Exception as e:
        return f"Error reading file: {e}"

def list_files(directory: str, extensions: list = None) -> list:
    """List all files in a directory."""
    path = Path(directory)
    files = []
    for f in path.rglob("*"):
        if f.is_file():
            if extensions is None or f.suffix in extensions:
                files.append(str(f))
    return files
