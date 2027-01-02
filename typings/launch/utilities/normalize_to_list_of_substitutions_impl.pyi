from ..some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType
from ..substitution import Substitution as Substitution
from .class_tools_impl import is_a_subclass as is_a_subclass

def normalize_to_list_of_substitutions(subs: SomeSubstitutionsType) -> list[Substitution]: ...
