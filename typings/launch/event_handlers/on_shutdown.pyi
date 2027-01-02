from ..event import Event as Event
from ..event_handler import BaseEventHandler as BaseEventHandler
from ..events import Shutdown as Shutdown
from ..launch_context import LaunchContext as LaunchContext
from ..some_entities_type import SomeEntitiesType as SomeEntitiesType
from ..utilities import is_a_subclass as is_a_subclass
from typing import Any, Callable

def gen_handler(entities: SomeEntitiesType) -> Callable[[Shutdown, LaunchContext], SomeEntitiesType]: ...

class OnShutdown(BaseEventHandler):
    def __init__(self, *, on_shutdown: SomeEntitiesType | Callable[[Shutdown, LaunchContext], SomeEntitiesType | None], **kwargs: Any) -> None: ...
    def handle(self, event: Event, context: LaunchContext) -> SomeEntitiesType | None: ...
    @property
    def handler_description(self) -> str: ...
    @property
    def matcher_description(self) -> str: ...
