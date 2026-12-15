from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from API.auth import Me
from BusinessLogic import notifications

router = APIRouter(prefix="/api")


@router.get("/events")
async def events(me: Me) -> StreamingResponse:
    return StreamingResponse(notifications.stream(me.name), media_type="text/event-stream")
