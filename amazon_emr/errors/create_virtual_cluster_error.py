from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.eks_request_throttled_exception import EksRequestThrottledException
from ..models.emr_containers_internal_server_exception import EmrContainersInternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException

CreateVirtualClusterErrorBody: TypeAlias = (
    ResourceNotFoundException | EksRequestThrottledException | EmrContainersInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateVirtualClusterError:
    def map(self, status_code: int, content: bytes) -> CreateVirtualClusterErrorBody:
        match status_code:
            case 400:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[EksRequestThrottledException](content)
            case 500:
                return decode_json[EmrContainersInternalServerException](content)
            case _:
                return RawError(status_code, content)


create_virtual_cluster_error_mapper: Final[ErrorMapper[CreateVirtualClusterErrorBody]] = _CreateVirtualClusterError()
