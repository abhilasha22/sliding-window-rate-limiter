from fastapi import FastAPI, HTTPException, Query
from rate_limiter import RateLimiter

app = FastAPI()
limiter = RateLimiter(max_requests_per_hour=5)

@app.get("/predict")
async def predict(user_id: str = Query(..., description="User ID")):
    if not limiter.allow(user_id):
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    return {"message": f"Request allowed for user {user_id}"}
