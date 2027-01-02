import signal as signal_module
from ...actions import ExecuteLocal as ExecuteLocal
from ...utilities import ensure_argument_type as ensure_argument_type
from .process_targeted_event import ProcessTargetedEvent as ProcessTargetedEvent
from typing import Callable

class SignalProcess(ProcessTargetedEvent):
    name: str
    def __init__(self, *, signal_number: str | signal_module.Signals, process_matcher: Callable[[ExecuteLocal], bool]) -> None: ...
    @property
    def signal(self) -> str | signal_module.Signals: ...
    @property
    def signal_name(self) -> str: ...
