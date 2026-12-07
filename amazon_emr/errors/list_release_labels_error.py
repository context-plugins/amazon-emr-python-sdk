from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListReleaseLabelsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListReleaseLabelsError:
    def map(self, status_code: int, content: bytes) -> ListReleaseLabelsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_release_labels_error_mapper: Final[ErrorMapper[ListReleaseLabelsErrorBody]] = _ListReleaseLabelsError()
