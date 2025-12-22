# Sliding Window Rate Limiter

This project implements an in-memory Sliding Window Log rate limiter designed for AI model serving APIs.

## Problem Statement
Limit each user to a fixed number of requests per hour per model to protect GPU resources and prevent abuse.

## Algorithm
- Uses Sliding Window Log technique
- Stores timestamps of each request
- Removes timestamps outside the window
- Enforces request limits accurately

## Design
- Single node
- In-memory
- Thread-unsafe by design (for simplicity)

## Usage
```python
from src.rate_limiter import RateLimiter

limiter = RateLimiter(100)

if limiter.allow("user1"):
    print("Request allowed")
else:
    print("Rate limit exceeded")


1. Clone the repository:
git clone <your-repo-url>
cd rate-limiter

2. Create a virtual environment:
python -m venv venv
venv\Scripts\activate     # Windows

3. Install dependencies (if any):
pip install -r requirements.txt



Bonus: Evolving to a Distributed Design

Current Implementation

.Single-node, in-memory
.Sliding Window Log algorithm
.Accurate but limited in scalability

Limitations

.Not distributed: multiple instances cannot share state
.Data loss on restart: in-memory storage is volatile
.Memory growth: high-traffic users may consume significant memory
.Concurrency issues: only single-threaded safe


Distributed Design with Redis

Data Model:

.Redis Sorted Set per user:

Key: rate_limit:{user_id}
Value: Sorted Set of request timestamps


Pseudo-Code:

def allow_request(user_id):
    now = current_time_ms()
    window_start = now - WINDOW_SIZE_MS

    redis.zadd(f"rate_limit:{user_id}", {now: now})
    redis.zremrangebyscore(f"rate_limit:{user_id}", 0, window_start)
    count = redis.zcard(f"rate_limit:{user_id}")

    return count <= MAX_REQUESTS


Concurrency & Atomicity:

.Use Redis Lua scripts to make check + add + cleanup atomic

Handling Clock Skew, Retries & Partial Failures

.Prefer server-side timestamps to avoid clock skew
.Implement idempotent retries with exponential backoff
.Gracefully degrade if Redis temporarily fails, log failures for monitoring

Integration with API Gateway or Sidecar

Client → API Gateway / Sidecar → Rate Limiter → Model Service


.Centralized rate limit enforcement
.Horizontal scaling across multiple instances
.Metrics & monitoring per user/service

Start the FastAPI server:
uvicorn main:app --reload

Testing the API (No curl required):
http://127.0.0.1:8000/predict?user_id=user123

After exceeding the limit, the API returns:
HTTP 429 - Rate limit exceeded

FastAPI provides an interactive UI:

http://127.0.0.1:8000/docs


Steps:

Open /predict
Click Try it out
Enter user_id
Click Execute