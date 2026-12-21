import time
import queue
import threading


class LeakyBucket:
    def __init__(self, rate: float, capacity: int):
        self.interval = 1 / rate
        self.queue = queue.Queue(maxsize=capacity)

        self.worker = threading.Thread(
            target=self._process,
            daemon=True
        )
        self.worker.start()

    def submit(self, request) -> bool:
        try:
            self.queue.put_nowait(request)
            return True
        except queue.Full:
            return False

    def _process(self):
        while True:
            request = self.queue.get()
            started = time.monotonic()

            try:
                request()
            except Exception as exc:
                print(f"Request failed: {exc}")
            finally:
                self.queue.task_done()

            elapsed = time.monotonic() - started
            time.sleep(max(0, self.interval - elapsed))


bucket = LeakyBucket(rate=2, capacity=5)
start = time.monotonic()


def request(i):
    elapsed = time.monotonic() - start
    print(f"Processed {i}: {elapsed:.2f}s")


for i in range(5):
    bucket.submit(lambda i=i: request(i))

bucket.queue.join()
