import time
import threading


class FixedInterval:
    def __init__(self, rate: float):
        self.interval = 1 / rate
        self.next_execution = 0.0
        self.lock = threading.Lock()

    def acquire(self):
        with self.lock:
            now = time.monotonic()
            wait = self.next_execution - now

            if wait > 0:
                time.sleep(wait)

            self.next_execution = (time.monotonic() + self.interval)


limiter = FixedInterval(rate=2)
start = time.monotonic()

for i in range(5):
    print(time.monotonic())
    limiter.acquire()
    print(i, round(time.monotonic() - start, 3))
