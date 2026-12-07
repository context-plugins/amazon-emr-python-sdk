from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddInstanceFleetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddInstanceFleetError:
    def map(self, status_code: int, content: bytes) -> AddInstanceFleetErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_instance_fleet_error_mapper: Final[ErrorMapper[AddInstanceFleetErrorBody]] = _AddInstanceFleetError()
