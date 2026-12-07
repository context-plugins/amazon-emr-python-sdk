from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeJobFlowsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeJobFlowsError:
    def map(self, status_code: int, content: bytes) -> DescribeJobFlowsErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_job_flows_error_mapper: Final[ErrorMapper[DescribeJobFlowsErrorBody]] = _DescribeJobFlowsError()
