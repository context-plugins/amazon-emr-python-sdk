from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyInstanceGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyInstanceGroupsError:
    def map(self, status_code: int, content: bytes) -> ModifyInstanceGroupsErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_instance_groups_error_mapper: Final[ErrorMapper[ModifyInstanceGroupsErrorBody]] = _ModifyInstanceGroupsError()
