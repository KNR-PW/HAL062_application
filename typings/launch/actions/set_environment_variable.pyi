from ..action import Action as Action
from ..frontend import Entity as Entity, Parser as Parser, expose_action as expose_action
from ..launch_context import LaunchContext as LaunchContext
from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from ..substitution import Substitution as Substitution
from ..utilities import normalize_to_list_of_substitutions as normalize_to_list_of_substitutions, perform_substitutions as perform_substitutions
from typing import Any

class SetEnvironmentVariable(Action):
    def __init__(self, name: SomeSubstitutionsType, value: SomeSubstitutionsType, **kwargs: Any) -> None: ...
    @classmethod
    def parse(cls, entity: Entity, parser: Parser) -> tuple[type['SetEnvironmentVariable'], dict[str, Any]]: ...
    @property
    def name(self) -> list[Substitution]: ...
    @property
    def value(self) -> list[Substitution]: ...
    def execute(self, context: LaunchContext) -> None: ...
