from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.identity_type_delete_studio_session_mapping_input import IdentityTypeDeleteStudioSessionMappingInputOrStr


class DeleteStudioSessionMappingInput(SdkBaseModel):
    studio_id: str = Field(alias="StudioId")
    """The ID of the Amazon EMR Studio."""

    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """The globally unique identifier (GUID) of the user or group to remove from the Amazon EMR Studio. For more
    information, see UserId and GroupId in the IAM Identity Center Identity Store API Reference. Either IdentityName or
    IdentityId must be specified."""

    identity_name: Optional[str] = Field(default=UNSET, alias="IdentityName")
    """The name of the user name or group to remove from the Amazon EMR Studio. For more information, see UserName and
    DisplayName in the IAM Identity Center Store API Reference. Either IdentityName or IdentityId must be specified."""

    identity_type: IdentityTypeDeleteStudioSessionMappingInputOrStr = Field(alias="IdentityType")
    """Specifies whether the identity to delete from the Amazon EMR Studio is a user or a group."""


class DeleteStudioSessionMappingInputDict(TypedDict):
    studio_id: str
    identity_id: NotRequired[str]
    identity_name: NotRequired[str]
    identity_type: IdentityTypeDeleteStudioSessionMappingInputOrStr
