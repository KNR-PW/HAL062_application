from ..frontend import Parser as Parser
from ..invalid_launch_file_error import InvalidLaunchFileError as InvalidLaunchFileError
from ..launch_description import LaunchDescription as LaunchDescription
from .frontend_launch_file_utilities import get_launch_description_from_frontend_launch_file as get_launch_description_from_frontend_launch_file
from .python_launch_file_utilities import get_launch_description_from_python_launch_file as get_launch_description_from_python_launch_file

def get_launch_description_from_any_launch_file(launch_file_path: str, *, parser: type[Parser] = ...) -> LaunchDescription: ...
