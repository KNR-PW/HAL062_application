from ..substitution import Substitution as Substitution

class InvalidConditionExpressionError(ValueError):
    def __init__(self, expression: str, unexpanded_expression: list[Substitution], valid_expressions: list[str]) -> None: ...
