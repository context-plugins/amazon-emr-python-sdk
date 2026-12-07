from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .certificate import Certificate, CertificateDict
from .configuration_overrides import ConfigurationOverrides, ConfigurationOverridesDict
from .enums.failure_reason import FailureReasonOrStr
from .enums.state_amazon_emr_endpoints_api import StateAmazonEmrEndpointsApiOrStr


class Endpoint(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the endpoint."""

    name: Optional[str] = UNSET
    """The name of the endpoint."""

    arn: Optional[str] = UNSET
    """The ARN of the endpoint."""

    virtual_cluster_id: Optional[str] = Field(default=UNSET, alias="virtualClusterId")
    """The ID of the endpoint's virtual cluster."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the endpoint."""

    state: Optional[StateAmazonEmrEndpointsApiOrStr] = UNSET
    """The state of the endpoint."""

    release_label: Optional[str] = Field(default=UNSET, alias="releaseLabel")
    """The EMR release version to be used for the endpoint."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The execution role ARN of the endpoint."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The certificate ARN of the endpoint. This field is under deprecation and will be removed in future."""

    certificate_authority: Optional[Certificate] = Field(default=UNSET, alias="certificateAuthority")
    configuration_overrides: Optional[ConfigurationOverrides] = Field(default=UNSET, alias="configurationOverrides")
    server_url: Optional[str] = Field(default=UNSET, alias="serverUrl")
    """The server URL of the endpoint."""

    auth_proxy_url: Optional[str] = Field(default=UNSET, alias="authProxyUrl")
    """The authentication proxy URL of the endpoint."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time when the endpoint was created."""

    security_group: Optional[str] = Field(default=UNSET, alias="securityGroup")
    """The security group configuration of the endpoint."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The subnet IDs of the endpoint."""

    state_details: Optional[str] = Field(default=UNSET, alias="stateDetails")
    """Additional details of the endpoint state."""

    failure_reason: Optional[FailureReasonOrStr] = Field(default=UNSET, alias="failureReason")
    """The reasons why the endpoint has failed."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags of the endpoint."""


class EndpointDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    arn: NotRequired[str]
    virtual_cluster_id: NotRequired[str]
    type_: NotRequired[str]
    state: NotRequired[StateAmazonEmrEndpointsApiOrStr]
    release_label: NotRequired[str]
    execution_role_arn: NotRequired[str]
    certificate_arn: NotRequired[str]
    certificate_authority: NotRequired[CertificateDict]
    configuration_overrides: NotRequired[ConfigurationOverridesDict]
    server_url: NotRequired[str]
    auth_proxy_url: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    security_group: NotRequired[str]
    subnet_ids: NotRequired[list[str]]
    state_details: NotRequired[str]
    failure_reason: NotRequired[FailureReasonOrStr]
    tags: NotRequired[dict[str, str]]
