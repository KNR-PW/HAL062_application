from launch import Action
from launch.frontend import Entity as Entity, Parser as Parser
from launch.launch_context import LaunchContext as LaunchContext
from launch.some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from launch.substitution import Substitution as Substitution
from launch_ros.ros_adapters import get_ros_node as get_ros_node

class SetUseSimTime(Action):
    def __init__(self, value: bool | SomeSubstitutionsType, **kwargs) -> None: ...
    @classmethod
    def parse(cls, entity: Entity, parser: Parser): ...
    @property
    def value(self) -> list[Substitution]: ...
    def execute(self, context: LaunchContext): ...
