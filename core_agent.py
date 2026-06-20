import json
import os
import asyncio
from anthropic import Anthropic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from contextlib import AsyncExitStack

def load_mcp_config(config_path="claude_desktop_config.json"):
    """Reads your existing Claude Desktop configurations."""
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Could not find {config_path} in the project root folder.")
    
    with open(config_path, "r") as f:
        return json.load(f)

class QAAgentRunner:
    """An execution runner that maps all local MCP tool configurations straight to Claude."""
    def __init__(self, config_path="claude_desktop_config.json"):
        self.config = load_mcp_config(config_path)
        self.client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
        
    async def run(self, user_prompt: str) -> str:
        servers = self.config.get("mcpServers", {})
        if not servers:
            return "No local MCP servers found configured inside your json profile file."
        
        # We use an AsyncExitStack to cleanly open and close multiple servers simultaneously
        async with AsyncExitStack() as stack:
            all_discovered_tools = []
            
            for server_name, server_details in servers.items():
                raw_command = server_details.get("command")
                
                # CRITICAL WINDOWS PATCH: Convert raw 'npx' into 'npx.cmd' so the OS subprocess can discover it
                if raw_command.lower() == "npx":
                    raw_command = "npx.cmd"
                
                server_params = StdioServerParameters(
                    command=raw_command,
                    args=server_details.get("args", []),
                    env={**os.environ, **server_details.get("env", {})}
                )
                
                try:
                    # Establish communication pipes for each tool server config
                    read_stream, write_stream = await stack.enter_async_context(stdio_client(server_params))
                    session = await stack.enter_async_context(ClientSession(read_stream, write_stream))
                    
                    # Initialize handshake
                    await session.initialize()
                    
                    # Gather tool definitions
                    available_tools = await session.list_tools()
                    for t in available_tools.tools:
                        all_discovered_tools.append(f"- [{server_name}] {t.name}: {t.description}")
                        
                except Exception as server_error:
                    # Log individual server startup failures safely without crashing the entire pipeline
                    print(f"Skipping server '{server_name}' due to error: {server_error}")
            
            if not all_discovered_tools:
                return "❌ All local MCP servers failed to start up. Ensure Node/Npx/Uv environment paths are configured correctly on Windows."

            # Setup systemic orchestration bounds for Claude 
            system_prompt = (
                "You are an expert autonomous Quality Assurance (QA) Automation Engineer Agent mapping workflows for Rahul Shetty Academy.\n"
                "Your task is to execute automated testing workflows using your connected tools.\n"
                "Always structure your results clearly, highlighting Passed vs Failed test blocks."
            )
            
            tools_context_string = "\n".join(all_discovered_tools)
            
            try:
                # Trigger the LLM query request call
                response = self.client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=2048,
                    system=system_prompt,
                    messages=[
                        {"role": "user", "content": f"Context: Connected to local QA environment containing these tools:\n{tools_context_string}\n\nTask: {user_prompt}"}
                    ]
                )
                return response.content.text
            except Exception as llm_error:
                return f"❌ Anthropic API routing execution error: {str(llm_error)}"

def initialize_testing_agent(config_path="claude_desktop_config.json"):
    return QAAgentRunner(config_path)
