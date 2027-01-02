import asyncio
from ..action import Action as Action
from ..event import Event as Event
from ..event_handlers import OnShutdown as OnShutdown
from ..launch_context import LaunchContext as LaunchContext
from ..some_entities_type import SomeEntitiesType as SomeEntitiesType
from ..utilities import ensure_argument_type as ensure_argument_type
from typing import Any, Awaitable, Callable, Iterable

class OpaqueCoroutine(Action):
    def __init__(self, *, coroutine: Callable[..., Awaitable[None]], args: Iterable[Any] | None = None, kwargs: dict[str, Any] | None = None, ignore_context: bool = False, **left_over_kwargs: Any) -> None: ...
    def execute(self, context: LaunchContext) -> None: ...
    def get_asyncio_future(self) -> asyncio.Future[None] | None: ...
