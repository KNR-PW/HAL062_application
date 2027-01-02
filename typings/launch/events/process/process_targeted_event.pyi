from ...actions import ExecuteLocal as ExecuteLocal
from ...event import Event as Event
from typing import Callable

class ProcessTargetedEvent(Event):
    name: str
    def __init__(self, *, process_matcher: Callable[[ExecuteLocal], bool]) -> None: ...
    @property
    def process_matcher(self) -> Callable[[ExecuteLocal], bool]: ...
