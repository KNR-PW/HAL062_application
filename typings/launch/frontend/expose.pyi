from ..action import Action as Action
from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from ..substitution import Substitution as Substitution
from .entity import Entity as Entity
from .parser import Parser as Parser
from typing import Any, Iterable

action_parse_methods: dict[str, Any]
substitution_parse_methods: dict[str, Any]

def instantiate_action(entity: Entity, parser: Parser) -> Action: ...
def instantiate_substitution(type_name: str, args: Iterable[SomeSubstitutionsType] | None = None) -> Substitution: ...
def expose_substitution(name: str): ...
def expose_action(name: str): ...
