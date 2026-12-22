import time
import threading


class FixedWindow:
    def __init__(self, limit: int, window: float):
        self.limit = limit
        self.window = window

        self.window_id = None
        self.count = 0
        self.lock = threading.Lock()

    def allow(self) -> bool:
        with self.lock:
            now = time.monotonic()

            current_window = int(now / self.window)

            # Reset when entering a new window
            if current_window != self.window_id:
                self.window_id = current_window
                self.count = 0

            if self.count >= self.limit:
                return False

            self.count += 1
            return True


limiter = FixedWindow(limit=3, window=1)

for i in range(5):
    print(i, limiter.allow())

time.sleep(1)

print(limiter.allow())
