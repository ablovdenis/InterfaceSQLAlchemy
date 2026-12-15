"""Уведомления о битвах. Очереди живут в памяти процесса: нужен один процесс uvicorn."""
import asyncio
from collections.abc import AsyncGenerator

from Schems.events import Invite

queues: dict[str, set[asyncio.Queue[str]]] = {}  # ключ - имя игрока


def deliver(player_name: str, boss: str) -> None:
    for queue in queues.get(player_name, set()):
        queue.put_nowait(Invite(boss=boss).model_dump_json())


async def stream(player_name: str) -> AsyncGenerator[str, None]:
    queue: asyncio.Queue[str] = asyncio.Queue()
    queues.setdefault(player_name, set()).add(queue)
    try:
        while True:
            try:
                yield f"data: {await asyncio.wait_for(queue.get(), 15)}\n\n"
            except TimeoutError:
                yield ": ping\n\n"
    finally:
        queues[player_name].discard(queue)
