from _typeshed import Incomplete

class InvalidLaunchFileError(Exception):
    __cause__: Incomplete
    def __init__(self, extension: str = '', *, likely_errors: list[Exception] | None = None) -> None: ...
