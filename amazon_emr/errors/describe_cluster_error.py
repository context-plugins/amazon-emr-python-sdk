from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeClusterError:
    def map(self, status_code: int, content: bytes) -> DescribeClusterErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_cluster_error_mapper: Final[ErrorMapper[DescribeClusterErrorBody]] = _DescribeClusterError()
