from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.emr_serverless_internal_server_exception import EmrServerlessInternalServerException
from ..models.emr_serverless_validation_exception import EmrServerlessValidationException

ListJobRunsAmazonEmrJobrunsApiErrorBody: TypeAlias = (
    EmrServerlessValidationException | EmrServerlessInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListJobRunsAmazonEmrJobrunsApiError:
    def map(self, status_code: int, content: bytes) -> ListJobRunsAmazonEmrJobrunsApiErrorBody:
        match status_code:
            case 400:
                return decode_json[EmrServerlessValidationException](content)
            case 500:
                return decode_json[EmrServerlessInternalServerException](content)
            case _:
                return RawError(status_code, content)


list_job_runs_amazon_emr_jobruns_api_error_mapper: Final[
    ErrorMapper[ListJobRunsAmazonEmrJobrunsApiErrorBody]
] = _ListJobRunsAmazonEmrJobrunsApiError()
