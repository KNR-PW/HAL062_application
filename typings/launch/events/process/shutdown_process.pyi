from ...actions import ExecuteLocal as ExecuteLocal
from .process_targeted_event import ProcessTargetedEvent as ProcessTargetedEvent
from typing import Callable

class ShutdownProcess(ProcessTargetedEvent):
    name: str
    def __init__(self, *, process_matcher: Callable[[ExecuteLocal], bool]) -> None: ...
