from ..action import Action as Action
from ..event import Event as Event
from ..launch_context import LaunchContext as LaunchContext
from ..utilities import is_a_subclass as is_a_subclass
from typing import Any

class EmitEvent(Action):
    def __init__(self, *, event: Event, **kwargs: Any) -> None: ...
    @property
    def event(self) -> Event: ...
    def execute(self, context: LaunchContext) -> None: ...
