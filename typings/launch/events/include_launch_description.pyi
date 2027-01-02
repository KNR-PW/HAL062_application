from ..event import Event as Event
from ..launch_description import LaunchDescription as LaunchDescription

class IncludeLaunchDescription(Event):
    name: str
    def __init__(self, launch_description: LaunchDescription) -> None: ...
    @property
    def launch_description(self) -> LaunchDescription: ...
