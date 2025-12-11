import asyncio
from openai import AsyncOpenAI
from agents import Agent, OpenAIChatCompletionsModel, Runner, set_tracing_disabled

gemini_api_key = "AIzaSyBjIl1sNgrQghVrEq6uOCNhloOeu1L3ltA"

client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

set_tracing_disabled(disabled=True)

async def main():
    try:
        agent = Agent(
            name="Assistant",
            instructions="You only respond in haikus.",
            model=OpenAIChatCompletionsModel(
                model="gemini-2.0-flash",
                openai_client=client
            ),
        )

        result = await Runner.run(
            agent,
            "Ask the AI (haiku style):",
        )

        print("\n=== Agent Response ===\n")
        print(result.final_output)

    except Exception as e:
        print("❌ Error occurred:\n", e)

if __name__ == "__main__":
    asyncio.run(main())
