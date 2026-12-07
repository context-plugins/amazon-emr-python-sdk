from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmrServerlessIdentityCenterConfiguration(SdkBaseModel):
    identity_center_instance_arn: Optional[str] = Field(default=UNSET, alias="identityCenterInstanceArn")
    """The ARN of the IAM Identity Center instance."""

    identity_center_application_arn: Optional[str] = Field(default=UNSET, alias="identityCenterApplicationArn")
    """The ARN of the EMR Serverless created IAM Identity Center Application that provides trusted-identity
    propagation."""

    user_background_sessions_enabled: Optional[bool] = Field(default=UNSET, alias="userBackgroundSessionsEnabled")
    """Enables user background sessions for this application so Livy sessions can continue running after users log out
    of their interactive notebook or their Identity Center sessions expire."""


class EmrServerlessIdentityCenterConfigurationDict(TypedDict):
    identity_center_instance_arn: NotRequired[str]
    identity_center_application_arn: NotRequired[str]
    user_background_sessions_enabled: NotRequired[bool]
