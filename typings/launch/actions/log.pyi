from ..action import Action as Action
from ..frontend import Entity as Entity, Parser as Parser, expose_action as expose_action
from ..launch_context import LaunchContext as LaunchContext
from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from ..substitution import Substitution as Substitution
from ..utilities import normalize_to_list_of_substitutions as normalize_to_list_of_substitutions
from typing import Any

class LogInterface(Action):
    def __init__(self, *, msg: SomeSubstitutionsType, level: SomeSubstitutionsType, **kwargs) -> None: ...
    @property
    def msg(self) -> list[Substitution]: ...
    @property
    def level(self) -> list[Substitution]: ...
    def execute(self, context: LaunchContext) -> None: ...

class Log(LogInterface):
    @classmethod
    def parse(cls, entity: Entity, parser: Parser) -> tuple[type['Log'], dict[str, Any]]: ...

class SharedLogSpecificParse(Action):
    @classmethod
    def parse(cls, entity: Entity, parser: Parser) -> tuple[type['SharedLogSpecificParse'], dict[str, Any]]: ...

class LogInfo(SharedLogSpecificParse, LogInterface):
    def __init__(self, *, msg: SomeSubstitutionsType, **kwargs) -> None: ...

class LogWarning(SharedLogSpecificParse, LogInterface):
    def __init__(self, *, msg: SomeSubstitutionsType, **kwargs) -> None: ...

class LogDebug(SharedLogSpecificParse, LogInterface):
    def __init__(self, *, msg: SomeSubstitutionsType, **kwargs) -> None: ...

class LogError(SharedLogSpecificParse, LogInterface):
    def __init__(self, *, msg: SomeSubstitutionsType, **kwargs) -> None: ...
