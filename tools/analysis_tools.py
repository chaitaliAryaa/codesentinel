import ast
import subprocess

def get_complexity_score(filepath: str) -> str:
    """Run radon cyclomatic complexity on a Python file."""
    result = subprocess.run(["radon", "cc", filepath, "-s", "-j"], capture_output=True, text=True)
    return result.stdout if result.stdout else result.stderr

def run_bandit_scan(directory: str) -> str:
    """Run Bandit security scanner on a directory."""
    result = subprocess.run(["bandit", "-r", directory, "-f", "json", "-q"], capture_output=True, text=True)
    return result.stdout if result.stdout else result.stderr

def get_function_list(filepath: str) -> list:
    """Extract all function/class names from a Python file."""
    try:
        source = open(filepath, encoding="utf-8").read()
        tree = ast.parse(source)
        names = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                names.append(node.name)
        return names
    except Exception as e:
        return [f"AST parse error: {e}"]
