from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetUnhealthyNodeReplacementErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetUnhealthyNodeReplacementError:
    def map(self, status_code: int, content: bytes) -> SetUnhealthyNodeReplacementErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_unhealthy_node_replacement_error_mapper: Final[
    ErrorMapper[SetUnhealthyNodeReplacementErrorBody]
] = _SetUnhealthyNodeReplacementError()
