import time
from src.rate_limiter import RateLimiter


def test_rate_limiter_allows_within_limit():
    limiter = RateLimiter(max_requests_per_hour=100)

    for i in range(100):
        assert limiter.allow("user1") is True


def test_rate_limiter_blocks_after_limit():
    limiter = RateLimiter(max_requests_per_hour=3)

    assert limiter.allow("user1") is True
    assert limiter.allow("user1") is True
    assert limiter.allow("user1") is True

    # 4th request should be blocked
    assert limiter.allow("user1") is False


def test_rate_limiter_resets_after_window():
    limiter = RateLimiter(max_requests_per_hour=1)

    assert limiter.allow("user1") is True
    assert limiter.allow("user1") is False

    # Simulate time passing
    time.sleep(1)
    limiter.window_size = 0  # force expiration

    assert limiter.allow("user1") is True
