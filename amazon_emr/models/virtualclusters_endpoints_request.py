from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_overrides import ConfigurationOverrides, ConfigurationOverridesDict


class VirtualclustersEndpointsRequest(SdkBaseModel):
    name: str
    """The name of the managed endpoint."""

    type_: str = Field(alias="type")
    """The type of the managed endpoint."""

    release_label: str = Field(alias="releaseLabel")
    """The Amazon EMR release version."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The ARN of the execution role."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="certificateArn")
    """The certificate ARN provided by users for the managed endpoint. This field is under deprecation and will be
    removed in future releases."""

    configuration_overrides: Optional[ConfigurationOverrides] = Field(default=UNSET, alias="configurationOverrides")
    client_token: str = Field(alias="clientToken")
    """The client idempotency token for this create call."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags of the managed endpoint."""

    session_idle_timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="sessionIdleTimeoutInMinutes")
    """The number of idle minutes before the managed endpoint session times out."""


class VirtualclustersEndpointsRequestDict(TypedDict):
    name: str
    type_: str
    release_label: str
    execution_role_arn: str
    certificate_arn: NotRequired[str]
    configuration_overrides: NotRequired[ConfigurationOverridesDict]
    client_token: str
    tags: NotRequired[dict[str, str]]
    session_idle_timeout_in_minutes: NotRequired[int]
