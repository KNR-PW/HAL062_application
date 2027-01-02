from ..action import Action as Action
from ..event_handler import BaseEventHandler as BaseEventHandler
from ..launch_context import LaunchContext as LaunchContext
from typing import Any

class UnregisterEventHandler(Action):
    def __init__(self, event_handler: BaseEventHandler, **kwargs: Any) -> None: ...
    @property
    def event_handler(self) -> BaseEventHandler: ...
    def execute(self, context: LaunchContext) -> None: ...
