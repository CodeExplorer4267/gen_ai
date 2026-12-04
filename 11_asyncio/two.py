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

async def fetch_url(session,url):
    async with session.get(url) as response:
        print(f"Fetched url with status {response.status}")

async def main():
    urls=['https://httpbin.org/delay/2']*3
    async with aiohttp.ClientSession() as session:
        tasks=[fetch_url(session,url) for url in urls]
        await asyncio.gather(*tasks)  #The * operator unpacks your list of tasks so they are passed as individual arguments to asyncio.gather(). asyncio.gather() schedules all tasks onto the event loop at the same time. While one request is waiting on a remote server to respond, Python switches to sending or reading another request instead of sitting idle.

asyncio.run(main())
