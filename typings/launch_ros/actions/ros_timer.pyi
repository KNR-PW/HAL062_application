from launch.actions import TimerAction
from launch.frontend import Entity as Entity, Parser as Parser
from launch.launch_context import LaunchContext as LaunchContext
from launch.launch_description_entity import LaunchDescriptionEntity as LaunchDescriptionEntity
from launch.some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from launch_ros.ros_adapters import get_ros_node as get_ros_node
from typing import Iterable

class ROSTimer(TimerAction):
    def __init__(self, *, period: float | SomeSubstitutionsType, actions: Iterable[LaunchDescriptionEntity], **kwargs) -> None: ...
    @classmethod
    def parse(cls, entity: Entity, parser: Parser): ...
    def describe(self) -> str: ...
    def execute(self, context: LaunchContext): ...
