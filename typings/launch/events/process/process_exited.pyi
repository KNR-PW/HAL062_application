from .running_process_event import RunningProcessEvent as RunningProcessEvent
from typing import Any

class ProcessExited(RunningProcessEvent):
    name: str
    def __init__(self, *, returncode: int, **kwargs: Any) -> None: ...
    @property
    def returncode(self) -> int: ...
