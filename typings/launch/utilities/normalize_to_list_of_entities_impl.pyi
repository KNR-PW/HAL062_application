from ..launch_description_entity import LaunchDescriptionEntity as LaunchDescriptionEntity
from ..some_entities_type import SomeEntitiesType as SomeEntitiesType
from typing import Iterable

def normalize_to_list_of_entities(entities: Iterable[SomeEntitiesType]) -> list[LaunchDescriptionEntity]: ...
