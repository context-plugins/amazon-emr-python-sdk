from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.identity_type_get_studio_session_mapping_input import IdentityTypeGetStudioSessionMappingInputOrStr


class GetStudioSessionMappingInput(SdkBaseModel):
    studio_id: str = Field(alias="StudioId")
    """The ID of the Amazon EMR Studio."""

    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """The globally unique identifier (GUID) of the user or group. For more information, see UserId and GroupId in the
    IAM Identity Center Identity Store API Reference. Either IdentityName or IdentityId must be specified."""

    identity_name: Optional[str] = Field(default=UNSET, alias="IdentityName")
    """The name of the user or group to fetch. For more information, see UserName and DisplayName in the IAM Identity
    Center Identity Store API Reference. Either IdentityName or IdentityId must be specified."""

    identity_type: IdentityTypeGetStudioSessionMappingInputOrStr = Field(alias="IdentityType")
    """Specifies whether the identity to fetch is a user or a group."""


class GetStudioSessionMappingInputDict(TypedDict):
    studio_id: str
    identity_id: NotRequired[str]
    identity_name: NotRequired[str]
    identity_type: IdentityTypeGetStudioSessionMappingInputOrStr
