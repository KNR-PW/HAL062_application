from ..actions import Node as Node
from typing import Callable

def matches_node_name(node_name: str) -> Callable[[Node], bool]: ...
