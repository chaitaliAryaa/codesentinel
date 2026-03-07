from tinydb import TinyDB, Query
from datetime import datetime
import os

DB_PATH = "output/debt_db.json"

def save_debt_score(repo_path: str, score: int, breakdown: dict) -> str:
    """Save a tech debt score entry with timestamp."""
    os.makedirs("output", exist_ok=True)
    db = TinyDB(DB_PATH)
    db.insert({"repo": repo_path, "score": score, "breakdown": breakdown, "timestamp": datetime.now().isoformat()})
    return f"Saved debt score {score} for {repo_path}"

def get_debt_history(repo_path: str) -> list:
    """Retrieve all historical debt scores for a repo."""
    os.makedirs("output", exist_ok=True)
    db = TinyDB(DB_PATH)
    Repo = Query()
    return db.search(Repo.repo == repo_path)
