import asyncio
from agent_framework.azure import AzureOpenAIChatClient
from azure.identity import AzureCliCredential
from azure.core.credentials import AzureKeyCredential

agent = AzureOpenAIChatClient(
    credential=AzureCliCredential(),
    deployment_name="phi-4",  # <-- Replace with your actual deployment name
    endpoint="https://nisha-mhud460j-uaenorth.services.ai.azure.com/"  # <-- Replace with your actual endpoint
    ).create_agent(
    instructions="You are good at telling jokes.",
    name="Joker"
    )

async def main():
    result = await agent.run("Tell me a joke about a pirate.")
    print(result.text)

asyncio.run(main())


