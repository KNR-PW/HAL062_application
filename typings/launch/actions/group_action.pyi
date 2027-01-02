from ..action import Action as Action
from ..frontend import Entity as Entity, Parser as Parser, expose_action as expose_action
from ..launch_context import LaunchContext as LaunchContext
from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from .pop_environment import PopEnvironment as PopEnvironment
from .pop_launch_configurations import PopLaunchConfigurations as PopLaunchConfigurations
from .push_environment import PushEnvironment as PushEnvironment
from .push_launch_configurations import PushLaunchConfigurations as PushLaunchConfigurations
from .reset_environment import ResetEnvironment as ResetEnvironment
from .reset_launch_configurations import ResetLaunchConfigurations as ResetLaunchConfigurations
from .set_launch_configuration import SetLaunchConfiguration as SetLaunchConfiguration
from typing import Any, Iterable

class GroupAction(Action):
    def __init__(self, actions: Iterable[Action], *, scoped: bool = True, forwarding: bool = True, launch_configurations: dict[SomeSubstitutionsType, SomeSubstitutionsType] | None = None, **left_over_kwargs: Any) -> None: ...
    @classmethod
    def parse(cls, entity: Entity, parser: Parser) -> tuple[type['GroupAction'], dict[str, Any]]: ...
    def get_sub_entities(self) -> list[Action]: ...
    def execute(self, context: LaunchContext) -> list[Action]: ...
