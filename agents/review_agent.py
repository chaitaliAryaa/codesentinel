from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from tools.file_tools import read_file, list_files
from tools.analysis_tools import get_complexity_score, get_function_list

review_agent = LlmAgent(
    name="ReviewAgent",
    model="gemini-2.0-flash",
    instruction="""You are a senior software engineer doing a thorough code review.
    1. List all Python files using list_files
    2. Read each file with read_file
    3. Check complexity with get_complexity_score
    4. Identify code smells, dead code, poor naming, missing error handling
    5. Return a structured report with severity: HIGH / MEDIUM / LOW""",
    tools=[FunctionTool(read_file), FunctionTool(list_files), FunctionTool(get_complexity_score), FunctionTool(get_function_list)]
)
