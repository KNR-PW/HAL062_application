from launch import Action
from launch.frontend import Entity as Entity, Parser as Parser
from launch.launch_context import LaunchContext as LaunchContext
from launch.some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType

class SetParametersFromFile(Action):
    def __init__(self, filename: SomeSubstitutionsType, **kwargs) -> None: ...
    @classmethod
    def parse(cls, entity: Entity, parser: Parser): ...
    def execute(self, context: LaunchContext): ...
