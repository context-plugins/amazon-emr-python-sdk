from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopNotebookExecutionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopNotebookExecutionError:
    def map(self, status_code: int, content: bytes) -> StopNotebookExecutionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_notebook_execution_error_mapper: Final[ErrorMapper[StopNotebookExecutionErrorBody]] = _StopNotebookExecutionError()
