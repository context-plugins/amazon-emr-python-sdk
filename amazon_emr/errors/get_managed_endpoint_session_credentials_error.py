from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.emr_containers_internal_server_exception import EmrContainersInternalServerException
from ..models.request_throttled_exception import RequestThrottledException

GetManagedEndpointSessionCredentialsErrorBody: TypeAlias = (
    RequestThrottledException | EmrContainersInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetManagedEndpointSessionCredentialsError:
    def map(self, status_code: int, content: bytes) -> GetManagedEndpointSessionCredentialsErrorBody:
        match status_code:
            case 400:
                return decode_json[RequestThrottledException](content)
            case 500:
                return decode_json[EmrContainersInternalServerException](content)
            case _:
                return RawError(status_code, content)


get_managed_endpoint_session_credentials_error_mapper: Final[
    ErrorMapper[GetManagedEndpointSessionCredentialsErrorBody]
] = _GetManagedEndpointSessionCredentialsError()
