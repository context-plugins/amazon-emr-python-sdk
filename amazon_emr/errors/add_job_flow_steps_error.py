from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddJobFlowStepsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddJobFlowStepsError:
    def map(self, status_code: int, content: bytes) -> AddJobFlowStepsErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_job_flow_steps_error_mapper: Final[ErrorMapper[AddJobFlowStepsErrorBody]] = _AddJobFlowStepsError()
