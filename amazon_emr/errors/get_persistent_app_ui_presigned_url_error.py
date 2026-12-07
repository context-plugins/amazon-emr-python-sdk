from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPersistentAppUiPresignedUrlErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPersistentAppUiPresignedUrlError:
    def map(self, status_code: int, content: bytes) -> GetPersistentAppUiPresignedUrlErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_persistent_app_ui_presigned_url_error_mapper: Final[
    ErrorMapper[GetPersistentAppUiPresignedUrlErrorBody]
] = _GetPersistentAppUiPresignedUrlError()
