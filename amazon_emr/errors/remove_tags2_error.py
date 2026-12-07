from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RemoveTags2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RemoveTags2Error:
    def map(self, status_code: int, content: bytes) -> RemoveTags2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


remove_tags2_error_mapper: Final[ErrorMapper[RemoveTags2ErrorBody]] = _RemoveTags2Error()
