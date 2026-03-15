import asyncio
from http import client
from agent_framework.openai import OpenAIResponsesClient
from agent_framework.anthropic import AnthropicClient
from tools import PowerShellTools

class Agent:
    def __init__(self, name, instructions, provider):
        self.name = name
        self.instructions = instructions
        self.shell_tools = PowerShellTools()

        if provider == "openai":
            self.agent_client = OpenAIResponsesClient().as_agent(
                name=self.name,
                instructions=self.instructions,
                tools=self.shell_tools.run_powershell_command
            )
        elif provider == "anthropic":
            self.agent_client = AnthropicClient().as_agent(
                name=self.name,
                instructions=self.instructions,
                tools=self.shell_tools.run_powershell_command
            )
        else:
            raise ValueError(f"Unsupported provider: {provider}")

    async def act(self, message):
        async with self.agent_client as client:
            result = await client.run(message)
        return result.text
