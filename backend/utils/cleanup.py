import os
import time
import asyncio

async def schedule_cleanup(file_path: str, delay: int = 1):
    """
    Deletes the file after a delay.
    In v1, we might delete input immediately after read, but here we schedule it.
    """
    await asyncio.sleep(delay)
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            print(f"Cleaned up: {file_path}")
    except Exception as e:
        print(f"Error cleaning up {file_path}: {e}")
