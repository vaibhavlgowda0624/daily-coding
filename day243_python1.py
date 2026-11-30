import asyncio

async def welcome():
    print("Task started")
    await asyncio.sleep(2)
    print("Task completed")

asyncio.run(welcome())
