from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.emr_containers_internal_server_exception import EmrContainersInternalServerException
from ..models.validation_exception import ValidationException

ListJobTemplatesErrorBody: TypeAlias = ValidationException | EmrContainersInternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _ListJobTemplatesError:
    def map(self, status_code: int, content: bytes) -> ListJobTemplatesErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 500:
                return decode_json[EmrContainersInternalServerException](content)
            case _:
                return RawError(status_code, content)


list_job_templates_error_mapper: Final[ErrorMapper[ListJobTemplatesErrorBody]] = _ListJobTemplatesError()
