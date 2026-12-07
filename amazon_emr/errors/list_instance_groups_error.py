from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListInstanceGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListInstanceGroupsError:
    def map(self, status_code: int, content: bytes) -> ListInstanceGroupsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_instance_groups_error_mapper: Final[ErrorMapper[ListInstanceGroupsErrorBody]] = _ListInstanceGroupsError()
