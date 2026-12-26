import time
import threading


class AdaptiveThrottler:
    def __init__(
            self,
            initial_rate: float = 10,
            min_rate: float = 1,
            max_rate: float = 100,
            target_latency: float = 0.2
    ):
        self.rate = initial_rate
        self.min_rate = min_rate
        self.max_rate = max_rate
        self.target_latency = target_latency

        self.last_execution = None
        self.lock = threading.Lock()

    def acquire(self):
        while True:
            with self.lock:
                now = time.monotonic()
                interval = 1 / self.rate

                if self.last_execution is None:
                    self.last_execution = now
                    return

                wait = (
                        self.last_execution + interval - now
                )

                if wait <= 0:
                    self.last_execution = now
                    return

            time.sleep(wait)

    def update(self, latency: float, success: bool):
        with self.lock:
            overloaded = (
                    not success
                    or latency > self.target_latency
            )

            if overloaded:
                # Multiplicative Decrease
                self.rate = max(
                    self.min_rate,
                    self.rate * 0.5
                )
            else:
                # Additive Increase
                self.rate = min(
                    self.max_rate,
                    self.rate + 1
                )


throttler = AdaptiveThrottler(initial_rate=10)

responses = [
    (0.10, True),
    (0.12, True),
    (0.15, True),
    (0.50, True),
    (0.30, False),
    (0.10, True),
    (0.12, True),
]

for latency, success in responses:
    throttler.acquire()

    # Simulate API response
    time.sleep(latency)

    throttler.update(latency, success)

    print(
        f"Latency: {latency}s, "
        f"Rate: {throttler.rate:.2f} req/s"
    )
