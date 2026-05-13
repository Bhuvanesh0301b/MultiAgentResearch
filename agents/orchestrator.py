import asyncio
import os
from datetime import datetime
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from agents.research_agent import ResearchAgent
from agents.summarizer_agent import SummarizerAgent
from agents.report_agent import ReportAgent
from rich.console import Console
from rich.panel import Panel

console = Console()

class ResearchOrchestrator:
    def __init__(self):
        self.research_agent = ResearchAgent()
        self.summarizer_agent = SummarizerAgent()
        self.report_agent = ReportAgent()
        self.output_dir = Path(os.getenv("OUTPUT_DIR", "D:/MultiAgentResearch/outputs"))
        self.output_dir.mkdir(exist_ok=True)

    async def search_with_mcp(self, query: str) -> str:
        server_params = StdioServerParameters(
            command="python",
            args=["D:/MultiAgentResearch/mcp_servers/search_server.py"]
        )
        try:
            async with stdio_client(server_params) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    result = await session.call_tool("web_search", {"query": query, "num_results": 3})
                    return result.content[0].text if result.content else ""
        except Exception as e:
            return f"Search error: {str(e)}"

    async def save_with_mcp(self, filename: str, content: str, folder: str = "reports"):
        server_params = StdioServerParameters(
            command="python",
            args=["D:/MultiAgentResearch/mcp_servers/filesystem_server.py"]
        )
        try:
            async with stdio_client(server_params) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    await session.call_tool("save_document", {
                        "filename": filename,
                        "content": content,
                        "folder": folder
                    })
        except Exception as e:
            console.print(f"[red]MCP Save error: {e} — saving directly[/red]")
            folder_path = self.output_dir / folder
            folder_path.mkdir(exist_ok=True)
            (folder_path / filename).write_text(content, encoding="utf-8")

    async def run_research(self, topic: str) -> str:
        console.print(Panel(f"🔬 Starting Research: [bold cyan]{topic}[/bold cyan]", style="blue"))

        # Step 1: Research Plan
        console.print("\n[yellow]📋 Step 1: Creating Research Plan...[/yellow]")
        plan = self.research_agent.create_research_plan(topic)
        search_queries = plan.get("search_queries", [topic, f"{topic} overview", f"{topic} research"])
        console.print(f"[green]✅ Plan created — {len(search_queries)} queries ready[/green]")

        # Step 2: Web Searches via MCP
        console.print("\n[yellow]🔍 Step 2: Running Web Searches via MCP...[/yellow]")
        all_results = []
        for i, query in enumerate(search_queries[:3], 1):
            console.print(f"  Searching [{i}/3]: {query}")
            result = await self.search_with_mcp(query)
            all_results.append(f"### Query: {query}\n\n{result}")
        combined = "\n\n---\n\n".join(all_results)
        console.print("[green]✅ Searches complete[/green]")

        # Step 3: Summarize
        console.print("\n[yellow]📝 Step 3: Summarizing Findings...[/yellow]")
        summary = self.summarizer_agent.summarize(combined, topic)
        console.print("[green]✅ Summary ready[/green]")

        # Step 4: Generate Report
        console.print("\n[yellow]📄 Step 4: Writing Final Report...[/yellow]")
        report = self.report_agent.generate_report(summary, topic)
        console.print("[green]✅ Report ready[/green]")

        # Step 5: Save via MCP
        console.print("\n[yellow]💾 Step 5: Saving via MCP Filesystem Server...[/yellow]")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"report_{topic[:30].replace(' ', '_')}_{timestamp}.md"
        raw_file = f"raw_{timestamp}.txt"

        await self.save_with_mcp(report_file, report, "reports")
        await self.save_with_mcp(raw_file, combined, "raw_data")

        console.print(f"\n[bold green]🎉 Research Complete![/bold green]")
        console.print(f"[cyan]📁 Saved: D:/MultiAgentResearch/outputs/reports/{report_file}[/cyan]")

        return report