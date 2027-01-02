from ..events.lifecycle import StateTransition as StateTransition
from launch.event import Event as Event
from launch.event_handler import EventHandler
from launch.some_entities_type import SomeEntitiesType as SomeEntitiesType
from launch.some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from typing import Callable

class OnStateTransition(EventHandler):
    def __init__(self, *, entities: SomeEntitiesType, target_lifecycle_node: LifecycleNode | None = None, transition: SomeSubstitutionsType | None = None, start_state: SomeSubstitutionsType | None = None, goal_state: SomeSubstitutionsType | None = None, matcher: Callable[[Event], bool] | None = None, **kwargs) -> None: ...
    @property
    def handler_description(self) -> str: ...
    @property
    def matcher_description(self): ...
