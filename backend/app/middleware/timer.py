import time
from fastapi import Request



async def timer_middleware(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    end_time = time.perf_counter()
    duration = end_time - start_time
    response.headers["X-Process-Time"] = f"{duration:.4f}s"
    # here i want to make duration float upto max 4 decimal places to make it more readable
    # response.headers["X-Process-Time"] = f"{duration:.4f}"
    return response