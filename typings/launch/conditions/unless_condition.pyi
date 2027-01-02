from ..launch_context import LaunchContext as LaunchContext
from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from .if_condition import IfCondition as IfCondition

class UnlessCondition(IfCondition):
    def __init__(self, predicate_expression: SomeSubstitutionsType) -> None: ...
    def describe(self) -> str: ...
