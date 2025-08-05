from fastapi import FastAPI

from app.routes.events import events_routing_router

app = FastAPI()

app.include_router(events_routing_router, prefix="/api/events")


@app.get("/healthz")
def read_server_health():
    return {"status": "ok"}
 