from ..actions import TimerAction as TimerAction
from ..event import Event as Event

class TimerEvent(Event):
    name: str
    def __init__(self, *, timer_action: TimerAction) -> None: ...
    @property
    def timer_action(self) -> TimerAction: ...
