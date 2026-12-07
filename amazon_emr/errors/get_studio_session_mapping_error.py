from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetStudioSessionMappingErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetStudioSessionMappingError:
    def map(self, status_code: int, content: bytes) -> GetStudioSessionMappingErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_studio_session_mapping_error_mapper: Final[
    ErrorMapper[GetStudioSessionMappingErrorBody]
] = _GetStudioSessionMappingError()
