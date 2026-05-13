import asyncio
from pathlib import Path
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp import types

OUTPUT_DIR = Path("D:/MultiAgentResearch/outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

app = Server("filesystem-server")

@app.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="save_document",
            description="Save research content to a file",
            inputSchema={
                "type": "object",
                "properties": {
                    "filename": {"type": "string"},
                    "content": {"type": "string"},
                    "folder": {"type": "string", "default": "general"}
                },
                "required": ["filename", "content"]
            }
        ),
        types.Tool(
            name="read_document",
            description="Read a saved research document",
            inputSchema={
                "type": "object",
                "properties": {
                    "filename": {"type": "string"},
                    "folder": {"type": "string", "default": "general"}
                },
                "required": ["filename"]
            }
        ),
        types.Tool(
            name="list_documents",
            description="List all saved research documents",
            inputSchema={"type": "object", "properties": {}}
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict):
    if name == "save_document":
        folder = OUTPUT_DIR / arguments.get("folder", "general")
        folder.mkdir(exist_ok=True)
        filepath = folder / arguments["filename"]
        filepath.write_text(arguments["content"], encoding="utf-8")
        return [types.TextContent(type="text", text=f"✅ Saved to {filepath}")]

    elif name == "read_document":
        folder = OUTPUT_DIR / arguments.get("folder", "general")
        filepath = folder / arguments["filename"]
        if filepath.exists():
            return [types.TextContent(type="text", text=filepath.read_text(encoding="utf-8"))]
        return [types.TextContent(type="text", text="❌ File not found")]

    elif name == "list_documents":
        files = list(OUTPUT_DIR.rglob("*.txt")) + list(OUTPUT_DIR.rglob("*.md"))
        file_list = "\n".join(str(f.relative_to(OUTPUT_DIR)) for f in files)
        return [types.TextContent(type="text", text=file_list or "No documents found")]

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())