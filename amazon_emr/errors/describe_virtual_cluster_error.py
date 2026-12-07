from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.emr_containers_internal_server_exception import EmrContainersInternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException

DescribeVirtualClusterErrorBody: TypeAlias = ResourceNotFoundException | EmrContainersInternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _DescribeVirtualClusterError:
    def map(self, status_code: int, content: bytes) -> DescribeVirtualClusterErrorBody:
        match status_code:
            case 400:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[EmrContainersInternalServerException](content)
            case _:
                return RawError(status_code, content)


describe_virtual_cluster_error_mapper: Final[
    ErrorMapper[DescribeVirtualClusterErrorBody]
] = _DescribeVirtualClusterError()
