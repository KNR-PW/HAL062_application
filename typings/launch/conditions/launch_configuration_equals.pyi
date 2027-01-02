from ..condition import Condition as Condition
from ..launch_context import LaunchContext as LaunchContext
from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from ..substitution import Substitution as Substitution
from ..utilities import normalize_to_list_of_substitutions as normalize_to_list_of_substitutions, perform_substitutions as perform_substitutions

class LaunchConfigurationEquals(Condition):
    def __init__(self, launch_configuration_name: str, expected_value: SomeSubstitutionsType | None) -> None: ...
    def describe(self) -> str: ...
