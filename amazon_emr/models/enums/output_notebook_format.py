from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputNotebookFormat(str, Enum):
    """The output format for the notebook execution."""

    HTML = "HTML"

    __str__ = str.__str__


OutputNotebookFormatOrStr: TypeAlias = Annotated[OutputNotebookFormat | str, open_enum_validator(OutputNotebookFormat)]
