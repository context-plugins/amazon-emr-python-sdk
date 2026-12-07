from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.emr_serverless_internal_server_exception import EmrServerlessInternalServerException
from ..models.emr_serverless_resource_not_found_exception import EmrServerlessResourceNotFoundException
from ..models.emr_serverless_validation_exception import EmrServerlessValidationException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException

StartSessionAmazonEmrSessionApiErrorBody: TypeAlias = (
    EmrServerlessValidationException
    | ServiceQuotaExceededException
    | EmrServerlessResourceNotFoundException
    | ConflictException
    | EmrServerlessInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _StartSessionAmazonEmrSessionApiError:
    def map(self, status_code: int, content: bytes) -> StartSessionAmazonEmrSessionApiErrorBody:
        match status_code:
            case 400:
                return decode_json[EmrServerlessValidationException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 404:
                return decode_json[EmrServerlessResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[EmrServerlessInternalServerException](content)
            case _:
                return RawError(status_code, content)


start_session_amazon_emr_session_api_error_mapper: Final[
    ErrorMapper[StartSessionAmazonEmrSessionApiErrorBody]
] = _StartSessionAmazonEmrSessionApiError()
