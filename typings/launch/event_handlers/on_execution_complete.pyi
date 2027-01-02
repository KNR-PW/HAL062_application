from .. import Action as Action
from ..event import Event as Event
from ..events import ExecutionComplete as ExecutionComplete
from ..launch_context import LaunchContext as LaunchContext
from ..some_entities_type import SomeEntitiesType as SomeEntitiesType
from .on_action_event_base import OnActionEventBase as OnActionEventBase
from typing import Any, Callable

class OnExecutionComplete(OnActionEventBase):
    def __init__(self, *, target_action: Callable[[Action], bool] | Action | None = None, on_completion: SomeEntitiesType | Callable[[ExecutionComplete, LaunchContext], SomeEntitiesType | None], **kwargs: Any) -> None: ...
