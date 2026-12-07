from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.identity_type_variant_wafdqc import IdentityTypeVariantWafdqcOrStr


class SessionMappingDetail(SdkBaseModel):
    studio_id: Optional[str] = Field(default=UNSET, alias="StudioId")
    """The ID of the Amazon EMR Studio."""

    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """The globally unique identifier (GUID) of the user or group."""

    identity_name: Optional[str] = Field(default=UNSET, alias="IdentityName")
    """The name of the user or group. For more information, see UserName and DisplayName in the IAM Identity Center
    Identity Store API Reference."""

    identity_type: Optional[IdentityTypeVariantWafdqcOrStr] = Field(default=UNSET, alias="IdentityType")
    """Specifies whether the identity mapped to the Amazon EMR Studio is a user or a group."""

    session_policy_arn: Optional[str] = Field(default=UNSET, alias="SessionPolicyArn")
    """The Amazon Resource Name (ARN) of the session policy associated with the user or group."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time the session mapping was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The time the session mapping was last modified."""


class SessionMappingDetailDict(TypedDict):
    studio_id: NotRequired[str]
    identity_id: NotRequired[str]
    identity_name: NotRequired[str]
    identity_type: NotRequired[IdentityTypeVariantWafdqcOrStr]
    session_policy_arn: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
