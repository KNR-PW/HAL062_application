from ..action import Action as Action
from ..actions import ExecuteProcess as ExecuteProcess
from ..event import Event as Event
from ..events.process import ProcessStarted as ProcessStarted
from ..launch_context import LaunchContext as LaunchContext
from ..some_entities_type import SomeEntitiesType as SomeEntitiesType
from .on_action_event_base import OnActionEventBase as OnActionEventBase
from typing import Any, Callable

class OnProcessStart(OnActionEventBase):
    def __init__(self, *, target_action: Callable[[Action], bool] | Action | None = None, on_start: SomeEntitiesType | Callable[[ProcessStarted, LaunchContext], SomeEntitiesType | None], **kwargs: Any) -> None: ...
