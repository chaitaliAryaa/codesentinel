from google.adk.agents import LlmAgent
from agents.review_agent import review_agent
from agents.security_agent import security_agent
from agents.doc_agent import doc_agent
from agents.test_agent import test_agent
from agents.debt_tracker_agent import debt_tracker_agent

orchestrator = LlmAgent(
    name="CodeSentinel",
    model="gemini-2.0-flash",
    instruction="""You are CodeSentinel, an autonomous software quality guardian.
    - Code quality -> ReviewAgent
    - Security -> SecurityAgent
    - Documentation -> DocAgent
    - Test coverage -> TestAgent
    - Tech debt -> DebtTrackerAgent
    For FULL analysis run all agents in order: ReviewAgent, SecurityAgent, TestAgent, DocAgent, DebtTrackerAgent
    Compile results into one report with sections:
    ## Summary | ## Code Review | ## Security | ## Tests | ## Documentation | ## Debt Score""",
    sub_agents=[review_agent, security_agent, doc_agent, test_agent, debt_tracker_agent]
)
