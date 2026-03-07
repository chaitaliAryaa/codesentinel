import git

def get_git_log(repo_path: str, max_commits: int = 10) -> str:
    """Get recent git commit messages."""
    try:
        repo = git.Repo(repo_path)
        commits = list(repo.iter_commits(max_count=max_commits))
        return "\n".join([f"{c.hexsha[:7]} - {c.message.strip()}" for c in commits])
    except Exception as e:
        return f"Git error: {e}"

def get_git_diff(repo_path: str) -> str:
    """Get current uncommitted changes."""
    try:
        repo = git.Repo(repo_path)
        return repo.git.diff("HEAD")
    except Exception as e:
        return f"Git diff error: {e}"
