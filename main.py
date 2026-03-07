import asyncio
import argparse
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part
from agents.orchestrator import orchestrator

load_dotenv()
console = Console()

async def run_sentinel(repo_path: str, tasks: str = "full"):
    session_service = InMemorySessionService()
    runner = Runner(
        agent=orchestrator,
        app_name="CodeSentinel",
        session_service=session_service
    )
    session = await session_service.create_session(
        app_name="CodeSentinel",
        user_id="local_user"
    )
    prompt = f"Please analyze the codebase at: {repo_path}\nRun a {tasks} analysis and return a complete report."
    console.print(f"\n[bold green]CodeSentinel starting analysis on:[/bold green] {repo_path}\n")

    message = Content(role="user", parts=[Part(text=prompt)])

    async for event in runner.run_async(
        user_id="local_user",
        session_id=session.id,
        new_message=message
    ):
        if event.is_final_response():
            response = event.content.parts[0].text
            console.print(Markdown(response))
            os.makedirs("output/reports", exist_ok=True)
            from datetime import datetime
            report_path = f"output/reports/report_{datetime.now().strftime('%Y-%m-%d_%H-%M')}.md"
            with open(report_path, "w", encoding="utf-8") as f:
                f.write(response)
            console.print(f"\n[bold cyan]Report saved to:[/bold cyan] {report_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CodeSentinel")
    parser.add_argument("--path", required=True)
    parser.add_argument("--tasks", default="full", choices=["full", "review", "security", "docs", "tests", "debt"])
    args = parser.parse_args()
    asyncio.run(run_sentinel(args.path, args.tasks))
