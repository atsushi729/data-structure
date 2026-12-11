import time


class TokenBucketRateLimiter:
    def __init__(self, capacity: int, refill_rate: float):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.buckets = {}

    def allow_request(self, user_id: str) -> bool:
        now = time.monotonic()

        tokens, last_refill = self.buckets.get(user_id, (self.capacity, now))

        # Refill tokens based on elapsed time
        elapsed = now - last_refill

        tokens = min(
            self.capacity,
            tokens + elapsed * self.refill_rate
        )

        # Check if there are enough tokens for the request
        allowed = tokens >= 1

        if allowed:
            tokens -= 1

        self.buckets[user_id] = (tokens, now)

        return allowed


limiter = TokenBucketRateLimiter(
    capacity=5,
    refill_rate=2
)

for _ in range(7):
    print(limiter.allow_request("user_1"))

time.sleep(1)

print(limiter.allow_request("user_1"))
print(limiter.allow_request("user_1"))
print(limiter.allow_request("user_1"))
print(limiter.allow_request("user_1"))
print(limiter.allow_request("user_1"))
