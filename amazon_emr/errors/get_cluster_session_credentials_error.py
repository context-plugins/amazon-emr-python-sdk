from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetClusterSessionCredentialsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetClusterSessionCredentialsError:
    def map(self, status_code: int, content: bytes) -> GetClusterSessionCredentialsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_cluster_session_credentials_error_mapper: Final[
    ErrorMapper[GetClusterSessionCredentialsErrorBody]
] = _GetClusterSessionCredentialsError()
