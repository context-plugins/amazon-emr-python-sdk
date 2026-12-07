from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteSecurityConfigurationResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the deleted security configuration."""


class DeleteSecurityConfigurationResponseDict(TypedDict):
    id: NotRequired[str]
