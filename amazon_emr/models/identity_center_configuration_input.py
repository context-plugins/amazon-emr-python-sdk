from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdentityCenterConfigurationInput(SdkBaseModel):
    identity_center_instance_arn: Optional[str] = Field(default=UNSET, alias="identityCenterInstanceArn")
    """The ARN of the IAM Identity Center instance."""

    user_background_sessions_enabled: Optional[bool] = Field(default=UNSET, alias="userBackgroundSessionsEnabled")
    """Enables user background sessions for this application so Livy sessions can continue running after users log out
    of their interactive notebook or their Identity Center sessions expire."""


class IdentityCenterConfigurationInputDict(TypedDict):
    identity_center_instance_arn: NotRequired[str]
    user_background_sessions_enabled: NotRequired[bool]
