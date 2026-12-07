from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetOnClusterAppUiPresignedUrlErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetOnClusterAppUiPresignedUrlError:
    def map(self, status_code: int, content: bytes) -> GetOnClusterAppUiPresignedUrlErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_on_cluster_app_ui_presigned_url_error_mapper: Final[
    ErrorMapper[GetOnClusterAppUiPresignedUrlErrorBody]
] = _GetOnClusterAppUiPresignedUrlError()
