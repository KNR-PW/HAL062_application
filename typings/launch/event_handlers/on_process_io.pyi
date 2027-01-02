from ..action import Action as Action
from ..actions import ExecuteLocal as ExecuteLocal
from ..event import Event as Event
from ..events.process import ProcessIO as ProcessIO
from ..launch_context import LaunchContext as LaunchContext
from ..some_entities_type import SomeEntitiesType as SomeEntitiesType
from .on_action_event_base import OnActionEventBase as OnActionEventBase
from typing import Any, Callable

class OnProcessIO(OnActionEventBase):
    def __init__(self, *, target_action: Callable[[Action], bool] | Action | None = None, on_stdin: Callable[[ProcessIO], SomeEntitiesType | None] | None = None, on_stdout: Callable[[ProcessIO], SomeEntitiesType | None] | None = None, on_stderr: Callable[[ProcessIO], SomeEntitiesType | None] | None = None, **kwargs: Any) -> None: ...
