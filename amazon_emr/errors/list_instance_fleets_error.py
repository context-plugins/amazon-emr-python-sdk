from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListInstanceFleetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListInstanceFleetsError:
    def map(self, status_code: int, content: bytes) -> ListInstanceFleetsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_instance_fleets_error_mapper: Final[ErrorMapper[ListInstanceFleetsErrorBody]] = _ListInstanceFleetsError()
