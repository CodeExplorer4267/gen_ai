#Asyncio with multiprocess
#Example 1 : we have to get a data and encrypt that data
import asyncio
from concurrent.futures import ProcessPoolExecutor

def encrypt(data):
    return f"{data[::-1]}-3248"

async def main():
    loop=asyncio.get_running_loop()
    with ProcessPoolExecutor() as pool:
        result=await loop.run_in_executor(pool,encrypt,"Card-54839539")
        print(result)
        #it offloads the CPU heavy task to another process

# if __name__=="__main__":
#     # asyncio.run(main())

#Example 2 : create a logger where in background it constantly checks health. fetch order parallaly.
# we have to move the background task in a separate thread
import asyncio
import threading
import time

def health_check():
    while True:
        time.sleep(1)
        print(f"Health check succeded")


async def fetch_order():
        await asyncio.sleep(3)
        print("Order Fetched!!")
        
health_thread=threading.Thread(target=health_check,daemon=True).start()
asyncio.run(fetch_order())

