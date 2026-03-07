from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from tools.file_tools import read_file, list_files
from tools.analysis_tools import run_bandit_scan

security_agent = LlmAgent(
    name="SecurityAgent",
    model="gemini-2.0-flash",
    instruction="""You are a security engineer. Given a codebase directory:
    1. Run bandit scan using run_bandit_scan
    2. Read each file looking for hardcoded secrets, SQL injection, eval(), weak crypto
    3. Return findings ranked by severity: CRITICAL / HIGH / MEDIUM / LOW
    4. Include file path, line reference, and recommended fix""",
    tools=[FunctionTool(read_file), FunctionTool(list_files), FunctionTool(run_bandit_scan)]
)
