import asyncio
import time
import requests

URL_SYNC = "http://localhost:8000/api/songs"
URL_ASYNC = "http://localhost:8000/api/songs/async"

async def fetch_async(url, page):
    await asyncio.to_thread(requests.get(f"{url}?page_index={page}&page_size=5"))

async def run_async_load(url, n=100):
    tasks = [fetch_async(url, i % 10 + 1) for i in range(n)]
    await asyncio.gather(*tasks)

def run_sync_load(url, n=100):
    for i in range(n):
        requests.get(f"{url}?page_index={(i % 10) + 1}&page_size=5")

if __name__ == "__main__":
    print("Running sync test...")
    start = time.time()
    run_sync_load(URL_SYNC, 100)
    print(f"Sync total time: {time.time() - start:.2f}s")

    print("Running async test...")
    start = time.time()
    asyncio.run(run_async_load(URL_ASYNC, 100))
    print(f"Async total time: {time.time() - start:.2f}s")
