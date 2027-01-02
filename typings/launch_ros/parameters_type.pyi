import pathlib
from .parameter_descriptions import Parameter as ParameterDescription, ParameterFile as ParameterFile
from _typeshed import Incomplete
from launch.some_substitutions_type import SomeSubstitutionsType
from launch.substitution import Substitution
from typing import Sequence

SomeParameterFile = SomeSubstitutionsType | pathlib.Path | ParameterFile
SomeParameterName = Sequence[Substitution | str]
SomeParameterValue: Incomplete
SomeParameterValue_types_tuple: Incomplete
SomeParametersDict: Incomplete
SomeParameters = Sequence[SomeParameterFile | ParameterDescription | SomeParametersDict]
ParameterFile = ParameterFile
ParameterName = Sequence[Substitution]
ParameterValue: Incomplete
ParametersDict = dict[ParameterName, ParameterValue]
Parameters = Sequence[ParameterFile | ParametersDict | ParameterDescription]
EvaluatedParameterValue: Incomplete
EvaluatedParameters = Sequence[pathlib.Path | ParameterDescription | dict[str, EvaluatedParameterValue]]
