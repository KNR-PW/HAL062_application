from ..action import Action as Action
from ..launch_context import LaunchContext as LaunchContext
from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from ..substitution import Substitution as Substitution
from ..utilities import normalize_to_list_of_substitutions as normalize_to_list_of_substitutions, perform_substitutions as perform_substitutions
from typing import Any

class UnsetLaunchConfiguration(Action):
    def __init__(self, name: SomeSubstitutionsType, **kwargs: Any) -> None: ...
    @property
    def name(self) -> list[Substitution]: ...
    def execute(self, context: LaunchContext) -> None: ...
