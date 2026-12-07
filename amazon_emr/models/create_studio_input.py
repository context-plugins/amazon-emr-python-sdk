from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auth_mode import AuthModeOrStr
from .enums.idc_user_assignment import IdcUserAssignmentOrStr
from .tag_model import TagModel, TagModelDict


class CreateStudioInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A descriptive name for the Amazon EMR Studio."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A detailed description of the Amazon EMR Studio."""

    auth_mode: AuthModeOrStr = Field(alias="AuthMode")
    """Specifies whether the Studio authenticates users using IAM or IAM Identity Center."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the Amazon Virtual Private Cloud (Amazon VPC) to associate with the Studio."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """A list of subnet IDs to associate with the Amazon EMR Studio. A Studio can have a maximum of 5 subnets. The
    subnets must belong to the VPC specified by VpcId. Studio users can create a Workspace in any of the specified
    subnets."""

    service_role: str = Field(alias="ServiceRole")
    """The IAM role that the Amazon EMR Studio assumes. The service role provides a way for Amazon EMR Studio to
    interoperate with other Amazon Web Services services."""

    user_role: Optional[str] = Field(default=UNSET, alias="UserRole")
    """The IAM user role that users and groups assume when logged in to an Amazon EMR Studio. Only specify a UserRole
    when you use IAM Identity Center authentication. The permissions attached to the UserRole can be scoped down for
    each user or group using session policies."""

    workspace_security_group_id: str = Field(alias="WorkspaceSecurityGroupId")
    """The ID of the Amazon EMR Studio Workspace security group. The Workspace security group allows outbound network
    traffic to resources in the Engine security group, and it must be in the same VPC specified by VpcId."""

    engine_security_group_id: str = Field(alias="EngineSecurityGroupId")
    """The ID of the Amazon EMR Studio Engine security group. The Engine security group allows inbound network traffic
    from the Workspace security group, and it must be in the same VPC specified by VpcId."""

    default_s3_location: str = Field(alias="DefaultS3Location")
    """The Amazon S3 location to back up Amazon EMR Studio Workspaces and notebook files."""

    idp_auth_url: Optional[str] = Field(default=UNSET, alias="IdpAuthUrl")
    """The authentication endpoint of your identity provider (IdP). Specify this value when you use IAM authentication
    and want to let federated users log in to a Studio with the Studio URL and credentials from your IdP. Amazon EMR
    Studio redirects users to this endpoint to enter credentials."""

    idp_relay_state_parameter_name: Optional[str] = Field(default=UNSET, alias="IdpRelayStateParameterName")
    """The name that your identity provider (IdP) uses for its RelayState parameter. For example, RelayState or
    TargetSource. Specify this value when you use IAM authentication and want to let federated users log in to a Studio
    using the Studio URL. The RelayState parameter differs by IdP."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to associate with the Amazon EMR Studio. Tags are user-defined key-value pairs that consist of a
    required key string with a maximum of 128 characters, and an optional value string with a maximum of 256
    characters."""

    trusted_identity_propagation_enabled: Optional[bool] = Field(
        default=UNSET, alias="TrustedIdentityPropagationEnabled"
    )
    """A Boolean indicating whether to enable Trusted identity propagation for the Studio. The default value is
    false."""

    idc_user_assignment: Optional[IdcUserAssignmentOrStr] = Field(default=UNSET, alias="IdcUserAssignment")
    """Specifies whether IAM Identity Center user assignment is REQUIRED or OPTIONAL. If the value is set to REQUIRED,
    users must be explicitly assigned to the Studio application to access the Studio."""

    idc_instance_arn: Optional[str] = Field(default=UNSET, alias="IdcInstanceArn")
    """The ARN of the IAM Identity Center instance to create the Studio application."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="EncryptionKeyArn")
    """The KMS key identifier (ARN) used to encrypt Amazon EMR Studio workspace and notebook files when backed up to
    Amazon S3."""


class CreateStudioInputDict(TypedDict):
    name: str
    description: NotRequired[str]
    auth_mode: AuthModeOrStr
    vpc_id: str
    subnet_ids: list[str]
    service_role: str
    user_role: NotRequired[str]
    workspace_security_group_id: str
    engine_security_group_id: str
    default_s3_location: str
    idp_auth_url: NotRequired[str]
    idp_relay_state_parameter_name: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    trusted_identity_propagation_enabled: NotRequired[bool]
    idc_user_assignment: NotRequired[IdcUserAssignmentOrStr]
    idc_instance_arn: NotRequired[str]
    encryption_key_arn: NotRequired[str]
