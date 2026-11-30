import asyncio

async def calculate(number):
    await asyncio.sleep(1)
    return number * number

async def main():
    results = await asyncio.gather(
        calculate(4),
        calculate(5),
        calculate(6)
    )

    print(results)

asyncio.run(main())
