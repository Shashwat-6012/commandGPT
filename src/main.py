from agent import Agent
from dotenv import load_dotenv
import asyncio

# load environment variables from .env file
load_dotenv()

agent = Agent(name="PowerShellAgent",
              instructions="You are a PowerShell agent. Execute the PowerShell commands based on the User input and return the results.",
              provider="anthropic")

async def main():
    user_input = "Hey, can you tell me if gpgagent is running on my system or not?"
    response = await agent.act(user_input)

    print("STDOUT:")
    print(response)

if __name__ == "__main__":
    asyncio.run(main())