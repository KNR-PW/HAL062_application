from ..action import Action as Action
from ..frontend import Entity as Entity, Parser as Parser, expose_action as expose_action
from ..launch_context import LaunchContext as LaunchContext
from typing import Any

class ResetEnvironment(Action):
    def __init__(self, **kwargs: Any) -> None: ...
    @classmethod
    def parse(cls, entity: Entity, parser: Parser) -> tuple[type['ResetEnvironment'], dict[str, Any]]: ...
    def execute(self, context: LaunchContext) -> None: ...
