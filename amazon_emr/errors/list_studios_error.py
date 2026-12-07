from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListStudiosErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListStudiosError:
    def map(self, status_code: int, content: bytes) -> ListStudiosErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_studios_error_mapper: Final[ErrorMapper[ListStudiosErrorBody]] = _ListStudiosError()
