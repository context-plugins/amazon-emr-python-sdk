from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.auth_mode_studio import AuthModeStudioOrStr
from .enums.idc_user_assignment_studio import IdcUserAssignmentStudioOrStr
from .tag_model import TagModel, TagModelDict


class Studio(SdkBaseModel):
    studio_id: Optional[str] = Field(default=UNSET, alias="StudioId")
    """The ID of the Amazon EMR Studio."""

    studio_arn: Optional[str] = Field(default=UNSET, alias="StudioArn")
    """The Amazon Resource Name (ARN) of the Amazon EMR Studio."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the Amazon EMR Studio."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The detailed description of the Amazon EMR Studio."""

    auth_mode: Optional[AuthModeStudioOrStr] = Field(default=UNSET, alias="AuthMode")
    """Specifies whether the Amazon EMR Studio authenticates users with IAM or IAM Identity Center."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC associated with the Amazon EMR Studio."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The list of IDs of the subnets associated with the Amazon EMR Studio."""

    service_role: Optional[str] = Field(default=UNSET, alias="ServiceRole")
    """The name of the IAM role assumed by the Amazon EMR Studio."""

    user_role: Optional[str] = Field(default=UNSET, alias="UserRole")
    """The name of the IAM role assumed by users logged in to the Amazon EMR Studio. A Studio only requires a UserRole
    when you use IAM authentication."""

    workspace_security_group_id: Optional[str] = Field(default=UNSET, alias="WorkspaceSecurityGroupId")
    """The ID of the Workspace security group associated with the Amazon EMR Studio. The Workspace security group allows
    outbound network traffic to resources in the Engine security group and to the internet."""

    engine_security_group_id: Optional[str] = Field(default=UNSET, alias="EngineSecurityGroupId")
    """The ID of the Engine security group associated with the Amazon EMR Studio. The Engine security group allows
    inbound network traffic from resources in the Workspace security group."""

    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The unique access URL of the Amazon EMR Studio."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time the Amazon EMR Studio was created."""

    default_s3_location: Optional[str] = Field(default=UNSET, alias="DefaultS3Location")
    """The Amazon S3 location to back up Amazon EMR Studio Workspaces and notebook files."""

    idp_auth_url: Optional[str] = Field(default=UNSET, alias="IdpAuthUrl")
    """Your identity provider's authentication endpoint. Amazon EMR Studio redirects federated users to this endpoint
    for authentication when logging in to a Studio with the Studio URL."""

    idp_relay_state_parameter_name: Optional[str] = Field(default=UNSET, alias="IdpRelayStateParameterName")
    """The name of your identity provider's RelayState parameter."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags associated with the Amazon EMR Studio."""

    idc_instance_arn: Optional[str] = Field(default=UNSET, alias="IdcInstanceArn")
    """The ARN of the IAM Identity Center instance the Studio application belongs to."""

    trusted_identity_propagation_enabled: Optional[bool] = Field(
        default=UNSET, alias="TrustedIdentityPropagationEnabled"
    )
    """Indicates whether the Studio has Trusted identity propagation enabled. The default value is false."""

    idc_user_assignment: Optional[IdcUserAssignmentStudioOrStr] = Field(default=UNSET, alias="IdcUserAssignment")
    """Indicates whether the Studio has REQUIRED or OPTIONAL IAM Identity Center user assignment. If the value is set to
    REQUIRED, users must be explicitly assigned to the Studio application to access the Studio."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The KMS key identifier (ARN) used to encrypt Amazon EMR Studio workspace and notebook files when backed up to
    Amazon S3."""


class StudioDict(TypedDict):
    studio_id: NotRequired[str]
    studio_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    auth_mode: NotRequired[AuthModeStudioOrStr]
    vpc_id: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    service_role: NotRequired[str]
    user_role: NotRequired[str]
    workspace_security_group_id: NotRequired[str]
    engine_security_group_id: NotRequired[str]
    url: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    default_s3_location: NotRequired[str]
    idp_auth_url: NotRequired[str]
    idp_relay_state_parameter_name: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    idc_instance_arn: NotRequired[str]
    trusted_identity_propagation_enabled: NotRequired[bool]
    idc_user_assignment: NotRequired[IdcUserAssignmentStudioOrStr]
    encryption_key_arn: NotRequired[str]
