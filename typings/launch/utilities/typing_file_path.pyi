import os
import typing
from pathlib import Path

FilePath = typing.TypeVar('FilePath', str, bytes, os.PathLike[typing.Any], Path)
