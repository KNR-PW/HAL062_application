from ..launch_context import LaunchContext as LaunchContext
from ..substitution import Substitution as Substitution

def perform_substitutions(context: LaunchContext, subs: list[Substitution]) -> str: ...
