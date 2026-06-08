from fastmcp.client.transports import StdioTransport
from pydantic_ai.mcp import MCPToolset

run_python = MCPToolset(
    StdioTransport(
        command="deno",
        args=[
            "run",
            "-N",
            "-R=node_modules",
            "-W=node_modules",
            "--node-modules-dir=auto",
            "jsr:@pydantic/mcp-run-python",
            "stdio",
        ],
    )
)

context7 = MCPToolset(
    StdioTransport(
        command="npx",
        args=["-y", "@upstash/context7-mcp"],
    )
).prefixed("context")