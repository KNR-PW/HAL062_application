from ..descriptions import ComposableLifecycleNode as ComposableLifecycleNode, ComposableNode as ComposableNode
from ..ros_adapters import get_ros_node as get_ros_node
from ..utilities import add_node_name as add_node_name, evaluate_parameters as evaluate_parameters, get_node_name_count as get_node_name_count, make_namespace_absolute as make_namespace_absolute, prefix_namespace as prefix_namespace, to_parameters_list as to_parameters_list
from ..utilities.normalize_parameters import normalize_parameter_dict as normalize_parameter_dict
from .composable_node_container import ComposableNodeContainer as ComposableNodeContainer
from .lifecycle_transition import LifecycleTransition as LifecycleTransition
from launch.action import Action
from launch.frontend import Entity, Parser as Parser
from launch.launch_context import LaunchContext as LaunchContext
from launch.some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from launch_ros.parameter_descriptions import ParameterFile as ParameterFile

class LoadComposableNodes(Action):
    def __init__(self, *, composable_node_descriptions: list[ComposableNode], target_container: SomeSubstitutionsType | ComposableNodeContainer, **kwargs) -> None: ...
    @classmethod
    def parse(cls, entity: Entity, parser: Parser): ...
    def execute(self, context: LaunchContext) -> list[Action] | None: ...

def get_composable_node_load_request(composable_node_description: ComposableNode, context: LaunchContext): ...
