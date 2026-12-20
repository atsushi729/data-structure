import time
import threading


class TokenBucket:
    def __init__(self, rate: float, capacity: int):
        self.rate = rate
        self.capacity = capacity
        self.tokens = capacity
        self.last_refill = time.monotonic()
        self.lock = threading.Lock()

    def allow(self) -> bool:
        with self.lock:
            now = time.monotonic()
            elapsed = now - self.last_refill

            # Refill tokens
            self.tokens = min(
                self.capacity,
                self.tokens + elapsed * self.rate
            )

            self.last_refill = now

            # Consume a token
            if self.tokens >= 1:
                self.tokens -= 1
                return True

            return False


bucket = TokenBucket(rate=2, capacity=5)

for i in range(7):
    print(i, bucket.allow())

time.sleep(1)

print(bucket.allow())
print(bucket.allow())
print(bucket.allow())
