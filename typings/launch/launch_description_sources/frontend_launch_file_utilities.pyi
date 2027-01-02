from ..frontend import InvalidFrontendLaunchFileError as InvalidFrontendLaunchFileError, Parser as Parser
from ..launch_description import LaunchDescription as LaunchDescription

InvalidFrontendLaunchFileError = InvalidFrontendLaunchFileError

def get_launch_description_from_frontend_launch_file(frontend_launch_file_path: str, *, parser: type[Parser] = ...) -> LaunchDescription: ...
