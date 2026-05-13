from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from dotenv import load_dotenv

import asyncio
import os

load_dotenv()


async def main():

    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio",
            },

            # Comment temporarily if weather server not running
            # "weather": {
            #     "url": "http://localhost:8000/mcp",
            #     "transport": "streamable_http",
            # }
        }
    )

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file")

    model = ChatGroq(
        model="qwen/qwen3-32b",
        api_key=api_key
    )

    tools = await client.get_tools()

    agent = create_agent(model, tools)

    response = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "what's (3 + 5) x 12?"
                }
            ]
        }
    )

    print(response["messages"][-1].content)


asyncio.run(main())