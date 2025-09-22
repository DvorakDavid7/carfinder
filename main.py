import asyncio

from dotenv import load_dotenv
from browser_use import Agent, ChatOpenAI

load_dotenv()


async def main():
    llm = ChatOpenAI(model="gpt-4.1-mini")
    task = """
    1. Go to page www.sauto.cz.
    2. Click on the thing with following text: Abyste mohli pokračovat, potřebujeme vědět, jakou formou vám můžeme zobrazovat reklamu and click Souhlasím button.
    3. Use filters to find: audi A5 from 15 000 Kč to 200 000 Kč
    4. extract the links of the first 5 results and their prices.  
    """
    agent = Agent(task=task, llm=llm)
    history = await agent.run()

    print(history.final_result())


if __name__ == "__main__":
    asyncio.run(main())
