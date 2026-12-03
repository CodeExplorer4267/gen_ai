import asyncio

async def task1():
    print("Task1 is starting...")
    await asyncio.sleep(3)
    print("Task1 finished...")

async def task2():
    print("Task2 is starting...")
    print("Task2 is finished")

async def main():
    await asyncio.gather(task1(),task2())
    print("All tasks done!!")

asyncio.run(main())

