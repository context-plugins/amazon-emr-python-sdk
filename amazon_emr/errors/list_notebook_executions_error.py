from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListNotebookExecutionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListNotebookExecutionsError:
    def map(self, status_code: int, content: bytes) -> ListNotebookExecutionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_notebook_executions_error_mapper: Final[
    ErrorMapper[ListNotebookExecutionsErrorBody]
] = _ListNotebookExecutionsError()
