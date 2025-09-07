from agents.mcp import MCPServerStdio
from dotenv import load_dotenv
from agents import Agent, Runner, trace
load_dotenv()

async def main():
    params = {"command": "uv", "args": ["run", "date_server.py"]}
    async with MCPServerStdio(params=params, client_session_timeout_seconds=30) as server:
        mcp_tools = await server.list_tools()

    instructions = "You are able to consult a date server to get the current date and time."
    request = "What time is it?"
    model = "gpt-4.1-mini"

    async with MCPServerStdio(params=params, client_session_timeout_seconds=30) as mcp_server:
        agent = Agent(name="date_agent", instructions=instructions, model=model, mcp_servers=[mcp_server])
        with trace("account_manager"):
            result = await Runner.run(agent, request)
        print(result.final_output)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())