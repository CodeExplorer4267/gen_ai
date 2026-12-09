# Let's understand how Asyncio + Multiprocessing work together using a real-world example.
# Scenario: Image processing application


import asyncio
import time
from concurrent.futures import ProcessPoolExecutor

# CPU-intensive function
def process_image(number):
    print(f"Processing image {number}")

    # Simulate heavy CPU work
    result = sum(i * i for i in range(10_000_000))

    return f"Image {number} processed"


# I/O-bound function
async def download_image(number):
    print(f"Downloading image {number}")

    # Simulate network delay
    await asyncio.sleep(2)

    print(f"Image {number} downloaded")
    return number


async def main():

    loop = asyncio.get_running_loop()

    # Create multiple processes
    with ProcessPoolExecutor() as pool:

        # Download images concurrently
        images = await asyncio.gather(
            *(download_image(i) for i in range(1, 6))
        )

        print("\nStarting image processing...\n")

        # Process images in parallel
        tasks = [
            loop.run_in_executor(pool, process_image, image)
            for image in images
        ]

        results = await asyncio.gather(*tasks)

        print(results)


if __name__ == "__main__":
    start = time.time()

    asyncio.run(main())

    print("Total time:", time.time() - start)
