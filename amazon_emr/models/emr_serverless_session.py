from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .resource_utilization import ResourceUtilization, ResourceUtilizationDict
from .session_configuration_overrides import SessionConfigurationOverrides, SessionConfigurationOverridesDict
from .total_resource_utilization import TotalResourceUtilization, TotalResourceUtilizationDict


class EmrServerlessSession(SdkBaseModel):
    application_id: str = Field(alias="applicationId")
    """The ID of the application that the session belongs to."""

    session_id: str = Field(alias="sessionId")
    """The ID of the session."""

    arn: str
    """The Amazon Resource Name (ARN) of the session."""

    name: Optional[str] = UNSET
    """The optional name of the session."""

    state: str
    """The state of the session."""

    state_details: str = Field(alias="stateDetails")
    """Additional details about the current state of the session."""

    release_label: str = Field(alias="releaseLabel")
    """The Amazon EMR release label associated with the session."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the execution role for the session."""

    created_by: str = Field(alias="createdBy")
    """The IAM principal that created the session."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time that the session was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The date and time that the session was last updated."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time that the session moved to a running state."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The date and time that the session was terminated or failed."""

    idle_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="idleSince")
    """The date and time that the session became idle."""

    configuration_overrides: Optional[SessionConfigurationOverrides] = Field(
        default=UNSET, alias="configurationOverrides"
    )
    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="networkConfiguration")
    idle_timeout_minutes: Optional[int] = Field(default=UNSET, alias="idleTimeoutMinutes")
    """The idle timeout in minutes for the session. After the session remains idle for this duration, it is
    automatically terminated."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags assigned to the session."""

    total_resource_utilization: Optional[TotalResourceUtilization] = Field(
        default=UNSET, alias="totalResourceUtilization"
    )
    billed_resource_utilization: Optional[ResourceUtilization] = Field(default=UNSET, alias="billedResourceUtilization")
    total_execution_duration_seconds: Optional[int] = Field(default=UNSET, alias="totalExecutionDurationSeconds")
    """The total execution duration of the session in seconds."""


class EmrServerlessSessionDict(TypedDict):
    application_id: str
    session_id: str
    arn: str
    name: NotRequired[str]
    state: str
    state_details: str
    release_label: str
    execution_role_arn: str
    created_by: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    started_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    idle_since: NotRequired[RFC3339DateTime]
    configuration_overrides: NotRequired[SessionConfigurationOverridesDict]
    network_configuration: NotRequired[NetworkConfigurationDict]
    idle_timeout_minutes: NotRequired[int]
    tags: NotRequired[dict[str, str]]
    total_resource_utilization: NotRequired[TotalResourceUtilizationDict]
    billed_resource_utilization: NotRequired[ResourceUtilizationDict]
    total_execution_duration_seconds: NotRequired[int]
