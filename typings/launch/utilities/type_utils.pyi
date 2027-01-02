from ..launch_context import LaunchContext as LaunchContext
from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from ..substitution import Substitution as Substitution
from .ensure_argument_type_impl import ensure_argument_type as ensure_argument_type
from .normalize_to_list_of_substitutions_impl import normalize_to_list_of_substitutions as normalize_to_list_of_substitutions
from .perform_substitutions_impl import perform_substitutions as perform_substitutions
from _typeshed import Incomplete
from typing import Any, Sequence

ScalarTypesTuple: Incomplete
ListTypesTuple: Incomplete
AllowedTypesTuple: Incomplete
ScalarTypesType = type[int | float | bool | str]
ListTypesType = type[list[int] | list[float] | list[bool] | list[str]]
AllowedTypesType = ScalarTypesType | ListTypesType
ScalarValueType = int | float | bool | str
ListValueType = list[int] | list[float] | list[bool] | list[str]
SequenceValueType = Sequence[int] | Sequence[float] | Sequence[bool] | Sequence[str]
AllowedValueType = ScalarValueType | SequenceValueType
SomeScalarType = SomeSubstitutionsType | ScalarValueType
SomeSequenceType = Sequence[int | SomeSubstitutionsType] | Sequence[float | SomeSubstitutionsType] | Sequence[bool | SomeSubstitutionsType] | Sequence[str | SomeSubstitutionsType]
SomeValueType = SomeScalarType | SomeSequenceType
NormalizedScalarType = list[Substitution] | ScalarValueType
NormalizedSequenceType = list[int | list[Substitution]] | list[float | list[Substitution]] | list[bool | list[Substitution]] | list[str | list[Substitution]]
NormalizedValueType = NormalizedScalarType | NormalizedSequenceType
StrSomeScalarType = SomeScalarType
StrSomeSequenceType = Sequence[int | str] | Sequence[float | str] | Sequence[bool | str] | Sequence[str]
StrSomeValueType = StrSomeScalarType | StrSomeSequenceType

def is_typing_list(data_type: Any) -> bool: ...
def is_valid_scalar_type(data_type: AllowedTypesType) -> bool: ...
def extract_type(data_type: AllowedTypesType) -> tuple[ScalarTypesType, bool]: ...
def is_instance_of_valid_type(value: Any, *, can_be_str: bool = False) -> bool: ...
def is_instance_of(value: Any, data_type: AllowedTypesType | None = None, *, can_be_str: bool = False) -> bool: ...
def coerce_to_type(value: str, data_type: AllowedTypesType | None = None, *, can_be_str: bool = False) -> StrSomeValueType: ...
def coerce_list(value: list[str], data_type: ScalarTypesType | None = None, *, can_be_str: bool = False) -> StrSomeSequenceType: ...
def get_typed_value(value: str | list[str], data_type: AllowedTypesType | None, *, can_be_str: bool = False) -> StrSomeValueType: ...
def is_substitution(x): ...
def normalize_typed_substitution(value: SomeValueType, data_type: AllowedTypesType | None) -> NormalizedValueType: ...
def is_normalized_substitution(x: object) -> bool: ...
def perform_typed_substitution(context: LaunchContext, value: NormalizedValueType, data_type: AllowedTypesType | None) -> StrSomeValueType: ...
