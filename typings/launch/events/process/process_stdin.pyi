from .process_io import ProcessIO as ProcessIO
from typing import Any

class ProcessStdin(ProcessIO):
    name: str
    def __init__(self, *, text: bytes, **kwargs: Any) -> None: ...
