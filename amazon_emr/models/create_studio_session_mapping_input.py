from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.identity_type import IdentityTypeOrStr


class CreateStudioSessionMappingInput(SdkBaseModel):
    studio_id: str = Field(alias="StudioId")
    """The ID of the Amazon EMR Studio to which the user or group will be mapped."""

    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """The globally unique identifier (GUID) of the user or group from the IAM Identity Center Identity Store. For more
    information, see UserId and GroupId in the IAM Identity Center Identity Store API Reference. Either IdentityName or
    IdentityId must be specified, but not both."""

    identity_name: Optional[str] = Field(default=UNSET, alias="IdentityName")
    """The name of the user or group. For more information, see UserName and DisplayName in the IAM Identity Center
    Identity Store API Reference. Either IdentityName or IdentityId must be specified, but not both."""

    identity_type: IdentityTypeOrStr = Field(alias="IdentityType")
    """Specifies whether the identity to map to the Amazon EMR Studio is a user or a group."""

    session_policy_arn: str = Field(alias="SessionPolicyArn")
    """The Amazon Resource Name (ARN) for the session policy that will be applied to the user or group. You should
    specify the ARN for the session policy that you want to apply, not the ARN of your user role. For more information,
    see Create an Amazon EMR Studio User Role with Session Policies."""


class CreateStudioSessionMappingInputDict(TypedDict):
    studio_id: str
    identity_id: NotRequired[str]
    identity_name: NotRequired[str]
    identity_type: IdentityTypeOrStr
    session_policy_arn: str
