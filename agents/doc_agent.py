from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from tools.file_tools import read_file, list_files
from tools.git_tools import get_git_log

doc_agent = LlmAgent(
    name="DocAgent",
    model="gemini-2.0-flash",
    instruction="""You are a technical writer. Given a codebase:
    1. List all Python files with list_files
    2. Read each file and identify functions missing docstrings
    3. Generate Google-style docstrings for undocumented functions
    4. Get git log with get_git_log and generate a CHANGELOG.md entry
    5. Generate a README.md with project description, setup, usage, and module overview""",
    tools=[FunctionTool(read_file), FunctionTool(list_files), FunctionTool(get_git_log)]
)
