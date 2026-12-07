from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyClusterError:
    def map(self, status_code: int, content: bytes) -> ModifyClusterErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_cluster_error_mapper: Final[ErrorMapper[ModifyClusterErrorBody]] = _ModifyClusterError()
