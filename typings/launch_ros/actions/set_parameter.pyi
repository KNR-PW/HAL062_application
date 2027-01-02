from launch import Action
from launch.frontend import Entity as Entity, Parser as Parser
from launch.launch_context import LaunchContext as LaunchContext
from launch.some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from launch_ros.parameters_type import ParameterName as ParameterName, ParameterValue as ParameterValue, SomeParameterValue as SomeParameterValue
from launch_ros.utilities.evaluate_parameters import evaluate_parameter_dict as evaluate_parameter_dict
from launch_ros.utilities.normalize_parameters import normalize_parameter_dict as normalize_parameter_dict

class SetParameter(Action):
    def __init__(self, name: SomeSubstitutionsType, value: SomeParameterValue, **kwargs) -> None: ...
    @classmethod
    def parse(cls, entity: Entity, parser: Parser): ...
    @property
    def name(self) -> ParameterName: ...
    @property
    def value(self) -> ParameterValue: ...
    def execute(self, context: LaunchContext): ...
