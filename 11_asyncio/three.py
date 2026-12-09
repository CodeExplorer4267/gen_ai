#mix asyncio with threads
#without threads what will happen ?

import asyncio 
import time

async def task1():
    print(f"Task1 is starting...")
    time.sleep(3)
    print(f"Task1 Completed")

async def task2():
    print(f"Task2 is starting...")
    await asyncio.sleep(1)
    print(f"Task2 Completed")

async def main():
    await asyncio.gather(task1(),task2())

# asyncio.run(main())

# What happens?
# - Task 1 starts.
# - time.sleep(3) blocks the event loop.
# - Task 2 cannot execute during those 3 seconds.
# - Task 1 completes, then Task 2 runs.
#the blocking operation prevents concurrency.

#with threads -> 

def blocking_task():
    print(f"Task starting...")
    time.sleep(3)
    print(f"Ended...")

async def async_task():
    print(f"Async Task starting...")
    await asyncio.sleep(1)
    print(f"Async Ended...")

async def main():
    await asyncio.gather(
        asyncio.to_thread(blocking_task),
        async_task()
    )

asyncio.run(main())
