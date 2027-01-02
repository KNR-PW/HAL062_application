from ..action import Action as Action
from ..event import Event as Event

class ExecutionComplete(Event):
    name: str
    def __init__(self, *, action: Action) -> None: ...
    @property
    def action(self) -> Action: ...
