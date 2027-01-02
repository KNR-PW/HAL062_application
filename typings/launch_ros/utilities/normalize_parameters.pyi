from ..parameter_descriptions import ParameterFile as ParameterFile
from ..parameters_type import ParameterValue as ParameterValue, Parameters as Parameters, ParametersDict as ParametersDict, SomeParameterValue as SomeParameterValue, SomeParameters as SomeParameters, SomeParametersDict as SomeParametersDict
from launch.substitution import Substitution
from typing import Sequence as SequenceTypeHint

def normalize_parameter_dict(parameters: SomeParametersDict, *, _prefix: SequenceTypeHint[Substitution] | None = None) -> ParametersDict: ...
def normalize_parameters(parameters: SomeParameters) -> Parameters: ...
