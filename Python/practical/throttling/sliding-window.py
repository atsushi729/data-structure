import time
import threading
from collections import deque


class SlidingWindow:
    def __init__(self, limit: int, window: float):
        self.limit = limit
        self.window = window
        self.requests = deque()
        self.lock = threading.Lock()

    def allow(self) -> bool:
        with self.lock:
            now = time.monotonic()

            # Remove expired timestamps
            while (
                    self.requests
                    and self.requests[0] <= now - self.window
            ):
                self.requests.popleft()

            # Check the current window
            if len(self.requests) >= self.limit:
                return False

            self.requests.append(now)
            return True


limiter = SlidingWindow(limit=3, window=1)

for i in range(5):
    print(i, limiter.allow())

time.sleep(1)

print(limiter.allow())
