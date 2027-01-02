from ..action import Action as Action
from ..launch_context import LaunchContext as LaunchContext
from ..launch_description_entity import LaunchDescriptionEntity as LaunchDescriptionEntity
from ..utilities import ensure_argument_type as ensure_argument_type
from typing import Any, Callable, Iterable

class OpaqueFunction(Action):
    def __init__(self, *, function: Callable, args: Iterable[Any] | None = None, kwargs: dict[str, Any] | None = None, **left_over_kwargs: Any) -> None: ...
    def execute(self, context: LaunchContext) -> list[LaunchDescriptionEntity] | None: ...
