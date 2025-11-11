import asyncio

async def function():
    print('Inicio da função')
    await asyncio.sleep(3)
    print('Final da função')

asyncio.run(function())