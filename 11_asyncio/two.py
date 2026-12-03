# start building three different chais with their own delays 
import asyncio
import aiohttp
import time

async def build(name,delay):
    print(f"{name} is started")
    # time.sleep(delay)
    await asyncio.sleep(delay)
    print(f"{name}  ready!!")

async def main():
   await asyncio.gather(
       build("Masala chai",3),
       build("Ginger chai",5),
       build("Normal Chai",1) 
    )
# start=time.time()
# # asyncio.run(main())
# end=time.time()
# print(f"Total time:{end-start:.2f}") 


