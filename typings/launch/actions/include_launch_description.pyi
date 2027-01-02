from ..action import Action as Action
from ..frontend import Entity as Entity, Parser as Parser, expose_action as expose_action
from ..launch_context import LaunchContext as LaunchContext
from ..launch_description_entity import LaunchDescriptionEntity as LaunchDescriptionEntity
from ..launch_description_source import LaunchDescriptionSource as LaunchDescriptionSource
from ..launch_description_sources import AnyLaunchDescriptionSource as AnyLaunchDescriptionSource
from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from ..utilities import normalize_to_list_of_substitutions as normalize_to_list_of_substitutions, perform_substitutions as perform_substitutions
from .opaque_function import OpaqueFunction as OpaqueFunction
from .set_launch_configuration import SetLaunchConfiguration as SetLaunchConfiguration
from typing import Any, Iterable, Sequence

class IncludeLaunchDescription(Action):
    def __init__(self, launch_description_source: LaunchDescriptionSource | SomeSubstitutionsType, *, launch_arguments: Iterable[tuple[SomeSubstitutionsType, SomeSubstitutionsType]] | None = None, **kwargs: Any) -> None: ...
    @classmethod
    def parse(cls, entity: Entity, parser: Parser) -> tuple[type['IncludeLaunchDescription'], dict[str, Any]]: ...
    @property
    def launch_description_source(self) -> LaunchDescriptionSource: ...
    @property
    def launch_arguments(self) -> Sequence[tuple[SomeSubstitutionsType, SomeSubstitutionsType]]: ...
    def get_sub_entities(self) -> list[LaunchDescriptionEntity]: ...
    def execute(self, context: LaunchContext) -> list[SetLaunchConfiguration | LaunchDescriptionEntity]: ...
