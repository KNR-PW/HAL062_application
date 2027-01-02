from ..events.process import ProcessExited as ProcessExited
from ..launch_context import LaunchContext as LaunchContext
from .emit_event import EmitEvent as EmitEvent
from launch.frontend import Entity as Entity, Parser as Parser, expose_action as expose_action
from typing import Any

class Shutdown(EmitEvent):
    def __init__(self, *, reason: str = 'reason not given', **kwargs: Any) -> None: ...
    @classmethod
    def parse(cls, entity: Entity, parser: Parser) -> tuple[type['Shutdown'], dict[str, Any]]: ...
    def execute(self, context: LaunchContext) -> None: ...
