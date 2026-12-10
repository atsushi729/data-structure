import time
from collections import defaultdict, deque


class SlidingWindowRateLimiter:
    def __init__(self, limit: int, window_size: int):
        self.limit = limit
        self.window_size = window_size
        self.requests = defaultdict(deque)

    def allow_request(self, user_id: str) -> bool:
        now = time.monotonic()
        queue = self.requests[user_id]

        # Delete expired request
        while queue and queue[0] <= now - self.window_size:
            queue.popleft()

        # If it reaches the limit, deny the request
        if len(queue) >= self.limit:
            return False

        queue.append(now)
        return True


limiter = SlidingWindowRateLimiter(
    limit=3,
    window_size=5
)

print(limiter.allow_request("user_1"))  # True
print(limiter.allow_request("user_1"))  # True
print(limiter.allow_request("user_1"))  # True
print(limiter.allow_request("user_1"))  # False

print("=== Updating window : Sleep 5 seconds ===")
time.sleep(5)

print(limiter.allow_request("user_1"))  # True
print(limiter.allow_request("user_1"))  # True
print(limiter.allow_request("user_1"))  # True
print(limiter.allow_request("user_1"))  # False
print(limiter.allow_request("user_1"))  # False
