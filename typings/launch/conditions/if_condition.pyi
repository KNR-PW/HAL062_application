from ..condition import Condition as Condition
from ..launch_context import LaunchContext as LaunchContext
from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from ..utilities import normalize_to_list_of_substitutions as normalize_to_list_of_substitutions
from .evaluate_condition_expression_impl import evaluate_condition_expression as evaluate_condition_expression

class IfCondition(Condition):
    def __init__(self, predicate_expression: SomeSubstitutionsType) -> None: ...
    def describe(self) -> str: ...
