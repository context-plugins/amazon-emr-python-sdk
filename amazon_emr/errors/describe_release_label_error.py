from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeReleaseLabelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeReleaseLabelError:
    def map(self, status_code: int, content: bytes) -> DescribeReleaseLabelErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_release_label_error_mapper: Final[ErrorMapper[DescribeReleaseLabelErrorBody]] = _DescribeReleaseLabelError()
