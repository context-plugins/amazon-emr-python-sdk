from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartNotebookExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartNotebookExecutionError:
    def map(self, status_code: int, content: bytes) -> StartNotebookExecutionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_notebook_execution_error_mapper: Final[
    ErrorMapper[StartNotebookExecutionErrorBody]
] = _StartNotebookExecutionError()
