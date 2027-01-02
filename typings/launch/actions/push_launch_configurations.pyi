from ..action import Action as Action
from ..launch_context import LaunchContext as LaunchContext
from typing import Any

class PushLaunchConfigurations(Action):
    def __init__(self, **kwargs: Any) -> None: ...
    def execute(self, context: LaunchContext) -> None: ...
