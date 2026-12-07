from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetTerminationProtectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetTerminationProtectionError:
    def map(self, status_code: int, content: bytes) -> SetTerminationProtectionErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_termination_protection_error_mapper: Final[
    ErrorMapper[SetTerminationProtectionErrorBody]
] = _SetTerminationProtectionError()
