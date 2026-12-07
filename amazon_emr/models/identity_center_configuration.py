from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdentityCenterConfiguration(SdkBaseModel):
    enable_identity_center: Optional[bool] = Field(default=UNSET, alias="enableIdentityCenter")
    """Specifies whether Identity Center is enabled for the security configuration."""

    identity_center_application_assignment_required: Optional[bool] = Field(
        default=UNSET, alias="identityCenterApplicationAssignmentRequired"
    )
    """Specifies whether user assignment is required for the Identity Center application."""

    identity_center_instance_arn: Optional[str] = Field(default=UNSET, alias="identityCenterInstanceARN")
    """The Amazon Resource Name (ARN) of the Identity Center instance."""

    emr_identity_center_application_arn: Optional[str] = Field(default=UNSET, alias="emrIdentityCenterApplicationARN")
    """The Amazon Resource Name (ARN) of the Amazon EMR Identity Center application."""


class IdentityCenterConfigurationDict(TypedDict):
    enable_identity_center: NotRequired[bool]
    identity_center_application_assignment_required: NotRequired[bool]
    identity_center_instance_arn: NotRequired[str]
    emr_identity_center_application_arn: NotRequired[str]
