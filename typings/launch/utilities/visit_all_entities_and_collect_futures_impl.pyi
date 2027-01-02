import asyncio
from ..launch_context import LaunchContext as LaunchContext
from ..launch_description_entity import LaunchDescriptionEntity as LaunchDescriptionEntity

def visit_all_entities_and_collect_futures(entity: LaunchDescriptionEntity, context: LaunchContext) -> list[tuple[LaunchDescriptionEntity, asyncio.Future[None]]]: ...
