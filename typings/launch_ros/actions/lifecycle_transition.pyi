import launch
from _typeshed import Incomplete
from launch import LaunchContext as LaunchContext, SomeSubstitutionsType as SomeSubstitutionsType
from launch.action import Action
from launch_ros.event_handlers import OnStateTransition as OnStateTransition
from launch_ros.events.lifecycle import ChangeState as ChangeState, StateTransition as StateTransition
from launch_ros.events.matchers import matches_node_name as matches_node_name
from typing import Iterable

class LifecycleTransition(Action):
    transition_targets: Incomplete
    def __init__(self, *, lifecycle_node_names: Iterable[SomeSubstitutionsType], transition_ids: Iterable[int | SomeSubstitutionsType], **kwargs) -> None: ...
    def execute(self, context: launch.LaunchContext) -> list[Action] | None: ...

def match_node_name_start_goal(node_name: str, start_state: str, goal_state: str): ...
def match_node_name_goal(node_name: str, goal_state: str): ...
