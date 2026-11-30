import asyncio

async def download(name, delay):
    print("Starting:", name)
    await asyncio.sleep(delay)
    print("Finished:", name)

async def main():
    await asyncio.gather(
        download("File A", 2),
        download("File B", 1),
        download("File C", 3)
    )

asyncio.run(main())
