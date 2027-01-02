from .substitution import Substitution as Substitution
from _typeshed import Incomplete
from pathlib import Path
from typing import Iterable

SomeSubstitutionsType = str | Path | Substitution | Iterable[str | Path | Substitution]
SomeSubstitutionsType_types_tuple: Incomplete
