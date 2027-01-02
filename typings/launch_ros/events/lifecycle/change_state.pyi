from ...actions import LifecycleNode as LifecycleNode
from _typeshed import Incomplete
from launch.event import Event
from typing import Callable

class ChangeState(Event):
    name: str
    valid_transitions: Incomplete
    valid_states: Incomplete
    def __init__(self, *, lifecycle_node_matcher: Callable[[LifecycleNode], bool], transition_id: int) -> None: ...
    @property
    def lifecycle_node_matcher(self) -> Callable[[LifecycleNode], bool]: ...
    @property
    def transition_id(self) -> int: ...
