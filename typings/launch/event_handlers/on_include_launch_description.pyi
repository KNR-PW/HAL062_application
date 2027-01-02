from ..event_handler import EventHandler as EventHandler
from ..events import IncludeLaunchDescription as IncludeLaunchDescription
from ..utilities import is_a_subclass as is_a_subclass
from typing import Any

class OnIncludeLaunchDescription(EventHandler):
    def __init__(self, **kwargs: Any) -> None: ...
    @property
    def handler_description(self) -> str: ...
    @property
    def matcher_description(self) -> str: ...
