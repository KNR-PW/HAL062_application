import rclpy.parameter
from ..parameters_type import EvaluatedParameters as EvaluatedParameters
from .evaluate_parameters import evaluate_parameter_dict as evaluate_parameter_dict
from .normalize_parameters import normalize_parameter_dict as normalize_parameter_dict
from launch.launch_context import LaunchContext as LaunchContext

def is_node_name_matched(node_name: str, node_fqn: str) -> bool: ...
def to_parameters_list(context: LaunchContext, node_name: str, namespace: str, evaluated_parameters: EvaluatedParameters) -> list[rclpy.parameter.Parameter]: ...
