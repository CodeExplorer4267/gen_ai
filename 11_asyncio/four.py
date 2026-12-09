#Asyncio with multiprocess
#Example 1 :
import asyncio
from concurrent.futures import ProcessPoolExecutor

def encrypt(data):
    return f"{data[::-1]}-3248"

async def main():
    loop=asyncio.get_running_loop()
    with ProcessPoolExecutor() as pool:
        result=await loop.run_in_executor(pool,encrypt,"Card-54839539")
        print(result)

if __name__=="__main__":
    asyncio.run(main())

#Example 2 :
