import time


class FixedWindowRateLimiter:
    def __init__(self, limit: int, window_size: int):
        self.limit = limit
        self.window_size = window_size
        self.windows = {}

    def allow_request(self, user_id: str) -> bool:
        current_window = int(
            time.monotonic() // self.window_size
        )

        window, count = self.windows.get(
            user_id, (current_window, 0)
        )

        if window != current_window:
            window = current_window
            count = 0

        if count >= self.limit:
            return False

        self.windows[user_id] = (window, count + 1)
        return True


limiter = FixedWindowRateLimiter(
    limit=5,
    window_size=10
)

for _ in range(7):
    print(limiter.allow_request("user_1"))
