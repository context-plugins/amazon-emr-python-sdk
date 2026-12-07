from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetKeepJobFlowAliveWhenNoStepsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetKeepJobFlowAliveWhenNoStepsError:
    def map(self, status_code: int, content: bytes) -> SetKeepJobFlowAliveWhenNoStepsErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_keep_job_flow_alive_when_no_steps_error_mapper: Final[
    ErrorMapper[SetKeepJobFlowAliveWhenNoStepsErrorBody]
] = _SetKeepJobFlowAliveWhenNoStepsError()
