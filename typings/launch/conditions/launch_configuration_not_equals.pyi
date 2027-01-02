from ..launch_context import LaunchContext as LaunchContext
from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from .launch_configuration_equals import LaunchConfigurationEquals as LaunchConfigurationEquals

class LaunchConfigurationNotEquals(LaunchConfigurationEquals):
    def __init__(self, launch_configuration_name: str, expected_value: SomeSubstitutionsType | None) -> None: ...
    def describe(self) -> str: ...
