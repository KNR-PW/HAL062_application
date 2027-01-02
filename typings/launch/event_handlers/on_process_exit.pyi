from ..action import Action as Action
from ..actions import ExecuteLocal as ExecuteLocal
from ..event import Event as Event
from ..events.process import ProcessExited as ProcessExited
from ..launch_context import LaunchContext as LaunchContext
from ..some_entities_type import SomeEntitiesType as SomeEntitiesType
from .on_action_event_base import OnActionEventBase as OnActionEventBase
from typing import Any, Callable

class OnProcessExit(OnActionEventBase):
    def __init__(self, *, target_action: Callable[[ExecuteLocal], bool] | ExecuteLocal | None = None, on_exit: SomeEntitiesType | Callable[[ProcessExited, LaunchContext], SomeEntitiesType | None], **kwargs: Any) -> None: ...
