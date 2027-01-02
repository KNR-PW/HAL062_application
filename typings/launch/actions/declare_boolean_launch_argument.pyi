from ..frontend import Entity as Entity, Parser as Parser, expose_action as expose_action
from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from .declare_launch_argument import DeclareLaunchArgument as DeclareLaunchArgument
from typing import Any

class DeclareBooleanLaunchArgument(DeclareLaunchArgument):
    def __init__(self, name: str, *, default_value: SomeSubstitutionsType | bool | None = None, **kwargs: Any) -> None: ...
    @classmethod
    def parse(cls, entity: Entity, parser: Parser) -> tuple[type['DeclareBooleanLaunchArgument'], dict[str, Any]]: ...
