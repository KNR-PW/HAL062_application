from ..launch_context import LaunchContext as LaunchContext
from ..substitution import Substitution as Substitution
from ..utilities import perform_substitutions as perform_substitutions
from .invalid_condition_expression_error import InvalidConditionExpressionError as InvalidConditionExpressionError
from _typeshed import Incomplete

VALID_TRUE_EXPRESSIONS: Incomplete
VALID_FALSE_EXPRESSIONS: Incomplete

def evaluate_condition_expression(context: LaunchContext, expression: list[Substitution]) -> bool: ...
