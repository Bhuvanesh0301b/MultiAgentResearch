import asyncio
import os
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp import types
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv("D:/MultiAgentResearch/.env")

app = Server("search-server")

@app.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="web_search",
            description="Search the web for research information using Tavily",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"},
                    "num_results": {"type": "integer", "default": 5}
                },
                "required": ["query"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict):
    if name == "web_search":
        api_key = os.getenv("TAVILY_API_KEY", "")
        query = arguments["query"]

        if not api_key:
            return [types.TextContent(type="text", text=f"[Mock] Results for: {query}")]

        try:
            client = TavilyClient(api_key=api_key)
            response = client.search(
                query=query,
                search_depth="advanced",
                max_results=arguments.get("num_results", 5)
            )
            results = response.get("results", [])
            output = "\n\n".join([
                f"**{r['title']}**\n{r['url']}\n{r.get('content', '')[:300]}"
                for r in results
            ])
            return [types.TextContent(type="text", text=output)]
        except Exception as e:
            return [types.TextContent(type="text", text=f"Search error: {str(e)}")]

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())