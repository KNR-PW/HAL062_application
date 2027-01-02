from .running_process_event import RunningProcessEvent as RunningProcessEvent
from typing import Any

class ProcessStarted(RunningProcessEvent):
    name: str
    def __init__(self, **kwargs: Any) -> None: ...
