from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .configuration import Configuration, ConfigurationDict
from .enums.state_amazon_emr_session_api import StateAmazonEmrSessionApiOrStr
from .session_monitoring_configuration import SessionMonitoringConfiguration, SessionMonitoringConfigurationDict
from .tag_model import TagModel, TagModelDict


class Session(SdkBaseModel):
    id: str = Field(alias="Id")
    """The ID of the session."""

    cluster_id: str = Field(alias="ClusterId")
    """The ID of the cluster that the session belongs to."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the session, if one was provided at creation time."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the session."""

    state: StateAmazonEmrSessionApiOrStr = Field(alias="State")
    """The current state of the session. Valid values are SUBMITTED, STARTING, STARTED, IDLE, BUSY, TERMINATING,
    TERMINATED, and FAILED."""

    state_change_reason: Optional[str] = Field(default=UNSET, alias="StateChangeReason")
    """A human-readable message describing the most recent state change."""

    release_label: Optional[str] = Field(default=UNSET, alias="ReleaseLabel")
    """The Amazon EMR release label of the cluster that the session is running on."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The execution role ARN for the session. Amazon EMR uses this role to access Amazon Web Services resources on your
    behalf during session execution."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The Amazon Web Services account ID that owns the session."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that the session was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time that the session was last updated."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartedAt")
    """The date and time that the session entered the STARTED state."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndedAt")
    """The date and time that the session was terminated or failed."""

    idle_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="IdleSince")
    """The date and time that the session last entered the IDLE state."""

    engine_configurations: Optional[list[Configuration]] = Field(default=UNSET, alias="EngineConfigurations")
    """The configuration overrides for the session. Only runtime configuration overrides are supported."""

    monitoring_configuration: Optional[SessionMonitoringConfiguration] = Field(
        default=UNSET, alias="MonitoringConfiguration"
    )
    session_idle_timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="SessionIdleTimeoutInMinutes")
    """The idle timeout, in minutes. If the session is idle for this duration, Amazon EMR automatically terminates
    it."""

    server_url: Optional[str] = Field(default=UNSET, alias="ServerUrl")
    """The Spark Connect server URL for the session. Use this URL with the Credentials returned by GetSessionEndpoint to
    connect directly to the session over VPC peering."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the session."""


class SessionDict(TypedDict):
    id: str
    cluster_id: str
    name: NotRequired[str]
    arn: str
    state: StateAmazonEmrSessionApiOrStr
    state_change_reason: NotRequired[str]
    release_label: NotRequired[str]
    execution_role_arn: NotRequired[str]
    account_id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    idle_since: NotRequired[RFC3339DateTime]
    engine_configurations: NotRequired[list[ConfigurationDict]]
    monitoring_configuration: NotRequired[SessionMonitoringConfigurationDict]
    session_idle_timeout_in_minutes: NotRequired[int]
    server_url: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
