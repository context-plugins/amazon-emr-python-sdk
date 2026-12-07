from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetVisibleToAllUsersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetVisibleToAllUsersError:
    def map(self, status_code: int, content: bytes) -> SetVisibleToAllUsersErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_visible_to_all_users_error_mapper: Final[ErrorMapper[SetVisibleToAllUsersErrorBody]] = _SetVisibleToAllUsersError()
