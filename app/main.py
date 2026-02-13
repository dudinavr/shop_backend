from fastapi import FastAPI
from app.api.orders.router import order_router

app = FastAPI()


@app.get("/")
async def status() -> dict[str, str]:
    return {"status": "OK"}


app.include_router(order_router, tags=["Orders"])
