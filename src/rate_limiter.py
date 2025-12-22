import time
from collections import defaultdict, deque


class RateLimiter:
    """
    Sliding Window Log Rate Limiter (In-Memory, Single Node)
    """

    def __init__(self, max_requests_per_hour: int):
        self.max_requests = max_requests_per_hour
        self.window_size = 3600  # 1 hour in seconds
        self.user_requests = defaultdict(deque)

    def allow(self, user_id: str) -> bool:
        """
        Returns True if request is allowed, False otherwise.
        """
        current_time = time.time()
        window_start = current_time - self.window_size
        requests = self.user_requests[user_id]

        # Remove timestamps outside the sliding window
        while requests and requests[0] < window_start:
            requests.popleft()

        # Check if limit exceeded
        if len(requests) >= self.max_requests:
            return False

        # Allow request
        requests.append(current_time)
        return True
