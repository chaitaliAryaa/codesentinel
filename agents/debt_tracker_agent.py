from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from tools.storage_tools import save_debt_score, get_debt_history
from tools.analysis_tools import get_complexity_score, run_bandit_scan
from tools.file_tools import list_files

debt_tracker_agent = LlmAgent(
    name="DebtTrackerAgent",
    model="gemini-2.0-flash",
    instruction="""You are a tech debt analyst. Given a repo path:
    1. Run complexity analysis on all Python files
    2. Run security scan to get vulnerability count
    3. Calculate a debt score 0-100: 90-100=Clean, 70-89=Acceptable, 50-69=Concerning, Below 50=Critical
    4. Save the score with save_debt_score
    5. Retrieve history with get_debt_history
    6. Return current score, breakdown, trend, and recommendations""",
    tools=[FunctionTool(get_complexity_score), FunctionTool(run_bandit_scan), FunctionTool(list_files), FunctionTool(save_debt_score), FunctionTool(get_debt_history)]
)
