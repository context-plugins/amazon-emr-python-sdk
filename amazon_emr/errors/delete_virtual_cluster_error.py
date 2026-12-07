from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.emr_containers_internal_server_exception import EmrContainersInternalServerException
from ..models.validation_exception import ValidationException

DeleteVirtualClusterErrorBody: TypeAlias = ValidationException | EmrContainersInternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _DeleteVirtualClusterError:
    def map(self, status_code: int, content: bytes) -> DeleteVirtualClusterErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 500:
                return decode_json[EmrContainersInternalServerException](content)
            case _:
                return RawError(status_code, content)


delete_virtual_cluster_error_mapper: Final[ErrorMapper[DeleteVirtualClusterErrorBody]] = _DeleteVirtualClusterError()
