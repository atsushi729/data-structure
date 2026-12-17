import time


class Throttler:
    def __init__(self, rate: int):
        if rate <= 0:
            raise ValueError("rate must be positive")

        self.interval = 1 / rate
        self.last_execution = float("-inf")

    def acquire(self):
        elapsed = time.monotonic() - self.last_execution
        wait_time = self.interval - elapsed

        if wait_time > 0:
            time.sleep(wait_time)

        self.last_execution = time.monotonic()


throttler = Throttler(rate=2)

start = time.monotonic()

for i in range(5):
    throttler.acquire()

    elapsed = time.monotonic() - start
    print(f"Request {i + 1}: {elapsed:.2f}s")
