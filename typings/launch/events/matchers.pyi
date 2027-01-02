from ..action import Action as Action
from typing import Callable

def matches_action(target_action: Action) -> Callable[[Action], bool]: ...
