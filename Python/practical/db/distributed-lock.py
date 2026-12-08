import time
import uuid
import threading


class DistributedLock:
    _locks = {}
    _mutex = threading.Lock()

    def __init__(self, key: str, ttl: int = 30):
        self.key = key
        self.ttl = ttl
        self.token = None

    def acquire(self) -> bool:
        with self._mutex:
            now = time.monotonic()
            lock = self._locks.get(self.key)
            print(now)

            if lock and lock["expires_at"] > now:
                return False

            self.token = str(uuid.uuid4())

            self._locks[self.key] = {
                "token": self.token,
                "expires_at": now + self.ttl,
            }

            return True

    def release(self) -> bool:
        with self._mutex:
            lock = self._locks.get(self.key)

            if not lock or lock["token"] != self.token:
                return False

            if lock["expires_at"] <= time.monotonic():
                return False

            del self._locks[self.key]
            return True


lock_a = DistributedLock("batch_job", ttl=3)
lock_b = DistributedLock("batch_job", ttl=3)

print(lock_a.acquire())  # True
print(lock_b.acquire())  # False

print("============== Sleep =================")
time.sleep(3)

print(lock_b.acquire())  # True
print(lock_a.release())  # False
print(lock_b.release())  # True
