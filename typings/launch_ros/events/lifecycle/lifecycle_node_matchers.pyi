from ...actions import LifecycleNode as LifecycleNode
from typing import Callable

def matches_node_name(node_name: str) -> Callable[[LifecycleNode], bool]: ...
