from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.emr_serverless_internal_server_exception import EmrServerlessInternalServerException
from ..models.emr_serverless_resource_not_found_exception import EmrServerlessResourceNotFoundException
from ..models.emr_serverless_validation_exception import EmrServerlessValidationException

GetSessionEndpointErrorBody: TypeAlias = (
    EmrServerlessValidationException
    | EmrServerlessResourceNotFoundException
    | EmrServerlessInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetSessionEndpointError:
    def map(self, status_code: int, content: bytes) -> GetSessionEndpointErrorBody:
        match status_code:
            case 400:
                return decode_json[EmrServerlessValidationException](content)
            case 404:
                return decode_json[EmrServerlessResourceNotFoundException](content)
            case 500:
                return decode_json[EmrServerlessInternalServerException](content)
            case _:
                return RawError(status_code, content)


get_session_endpoint_error_mapper: Final[ErrorMapper[GetSessionEndpointErrorBody]] = _GetSessionEndpointError()
