from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreatePersistentAppUiErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreatePersistentAppUiError:
    def map(self, status_code: int, content: bytes) -> CreatePersistentAppUiErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_persistent_app_ui_error_mapper: Final[
    ErrorMapper[CreatePersistentAppUiErrorBody]
] = _CreatePersistentAppUiError()
