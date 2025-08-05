from fastapi import APIRouter

from .schema import EventSchema, EventListSchema

events_routing_router = APIRouter()


@events_routing_router.get("/routing")
def get_events() -> EventListSchema:
    return EventListSchema.model_validate({"results": [{"id": 1}, {"id": 2}]})


@events_routing_router.get("/routing/{event_id}")
def get_event(event_id: int) -> EventSchema:
    return EventSchema.model_validate({"id": event_id})
