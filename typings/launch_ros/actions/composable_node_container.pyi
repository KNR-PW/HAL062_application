from ..descriptions import ComposableLifecycleNode as ComposableLifecycleNode, ComposableNode as ComposableNode
from .node import Node as Node
from launch.action import Action as Action
from launch.frontend import Entity, Parser as Parser
from launch.launch_context import LaunchContext as LaunchContext
from launch.some_substitutions_type import SomeSubstitutionsType as SomeSubstitutionsType

class ComposableNodeContainer(Node):
    def __init__(self, *, name: SomeSubstitutionsType, namespace: SomeSubstitutionsType, composable_node_descriptions: list[ComposableNode] | None = None, **kwargs) -> None: ...
    @classmethod
    def parse(cls, entity: Entity, parser: Parser): ...
    def execute(self, context: LaunchContext) -> list[Action] | None: ...
