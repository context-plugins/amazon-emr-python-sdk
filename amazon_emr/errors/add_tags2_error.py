from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddTags2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddTags2Error:
    def map(self, status_code: int, content: bytes) -> AddTags2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_tags2_error_mapper: Final[ErrorMapper[AddTags2ErrorBody]] = _AddTags2Error()
