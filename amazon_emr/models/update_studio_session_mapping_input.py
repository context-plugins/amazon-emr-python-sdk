from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.identity_type_update_studio_session_mapping_input import IdentityTypeUpdateStudioSessionMappingInputOrStr


class UpdateStudioSessionMappingInput(SdkBaseModel):
    studio_id: str = Field(alias="StudioId")
    """The ID of the Amazon EMR Studio."""

    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """The globally unique identifier (GUID) of the user or group. For more information, see UserId and GroupId in the
    IAM Identity Center Identity Store API Reference. Either IdentityName or IdentityId must be specified."""

    identity_name: Optional[str] = Field(default=UNSET, alias="IdentityName")
    """The name of the user or group to update. For more information, see UserName and DisplayName in the IAM Identity
    Center Identity Store API Reference. Either IdentityName or IdentityId must be specified."""

    identity_type: IdentityTypeUpdateStudioSessionMappingInputOrStr = Field(alias="IdentityType")
    """Specifies whether the identity to update is a user or a group."""

    session_policy_arn: str = Field(alias="SessionPolicyArn")
    """The Amazon Resource Name (ARN) of the session policy to associate with the specified user or group."""


class UpdateStudioSessionMappingInputDict(TypedDict):
    studio_id: str
    identity_id: NotRequired[str]
    identity_name: NotRequired[str]
    identity_type: IdentityTypeUpdateStudioSessionMappingInputOrStr
    session_policy_arn: str
