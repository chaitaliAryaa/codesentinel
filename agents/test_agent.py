from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from tools.file_tools import read_file, list_files
from tools.analysis_tools import get_function_list

test_agent = LlmAgent(
    name="TestAgent",
    model="gemini-2.0-flash",
    instruction="""You are a QA engineer specializing in Python testing.
    1. List all Python files that are NOT test files
    2. Extract functions using get_function_list
    3. Read each file to understand logic
    4. Generate pytest unit tests with happy path, edge cases, and expected exceptions
    5. Return complete runnable pytest code""",
    tools=[FunctionTool(read_file), FunctionTool(list_files), FunctionTool(get_function_list)]
)
