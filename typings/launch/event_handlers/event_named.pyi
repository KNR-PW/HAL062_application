from ..event import Event as Event
from typing import Callable

def event_named(name: str) -> Callable[[Event], bool]: ...
