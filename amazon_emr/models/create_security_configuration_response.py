from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSecurityConfigurationResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the security configuration."""

    name: Optional[str] = UNSET
    """The name of the security configuration."""

    arn: Optional[str] = UNSET
    """The ARN (Amazon Resource Name) of the security configuration."""


class CreateSecurityConfigurationResponseDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    arn: NotRequired[str]
