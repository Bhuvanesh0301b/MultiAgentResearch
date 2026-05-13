import asyncio
import sys
import os

sys.path.insert(0, "D:/MultiAgentResearch")

from dotenv import load_dotenv
load_dotenv("D:/MultiAgentResearch/.env")

from agents.orchestrator import ResearchOrchestrator
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()

async def main():
    console.print(Panel(
        "🤖 [bold cyan]Multi-Agent Research Assistant[/bold cyan]\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "Powered by [bold]Claude AI[/bold] + [bold]MCP[/bold] + [bold]Tavily Search[/bold]\n"
        "Type [bold red]'quit'[/bold red] to exit",
        style="bold blue",
        expand=False
    ))

    orchestrator = ResearchOrchestrator()

    while True:
        topic = Prompt.ask("\n[bold yellow]🔎 Enter research topic[/bold yellow]")

        if topic.lower() in ["quit", "exit", "q"]:
            console.print("\n[red]👋 Goodbye![/red]")
            break

        if not topic.strip():
            console.print("[red]Please enter a valid topic.[/red]")
            continue

        try:
            report = await orchestrator.run_research(topic)
            console.print("\n" + "="*60)
            console.print("[bold green]📋 REPORT PREVIEW:[/bold green]")
            console.print(report[:800] + "\n...[full report saved to outputs folder]")
            console.print("="*60)
        except Exception as e:
            console.print(f"[red]❌ Error: {e}[/red]")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())