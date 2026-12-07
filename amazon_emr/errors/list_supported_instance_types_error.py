from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSupportedInstanceTypesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSupportedInstanceTypesError:
    def map(self, status_code: int, content: bytes) -> ListSupportedInstanceTypesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_supported_instance_types_error_mapper: Final[
    ErrorMapper[ListSupportedInstanceTypesErrorBody]
] = _ListSupportedInstanceTypesError()
