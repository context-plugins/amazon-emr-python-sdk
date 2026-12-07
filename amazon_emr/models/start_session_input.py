from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration import Configuration, ConfigurationDict
from .session_monitoring_configuration import SessionMonitoringConfiguration, SessionMonitoringConfigurationDict
from .tag_model import TagModel, TagModelDict


class StartSessionInput(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """An optional name for the session."""

    cluster_id: str = Field(alias="ClusterId")
    """The ID of the cluster on which to start the session."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The execution role ARN for the session. Amazon EMR uses this role to access Amazon Web Services resources on your
    behalf during session execution."""

    engine_configurations: Optional[list[Configuration]] = Field(default=UNSET, alias="EngineConfigurations")
    """The configuration overrides for the session. Only runtime configuration overrides are supported."""

    monitoring_configuration: Optional[SessionMonitoringConfiguration] = Field(
        default=UNSET, alias="MonitoringConfiguration"
    )
    session_idle_timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="SessionIdleTimeoutInMinutes")
    """The idle timeout, in minutes. If the session is idle for this duration, Amazon EMR EC2 automatically terminates
    it."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a
    request that completed successfully using the same client request token, the service returns the original response
    without performing the operation again."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to assign to the session."""


class StartSessionInputDict(TypedDict):
    name: NotRequired[str]
    cluster_id: str
    execution_role_arn: NotRequired[str]
    engine_configurations: NotRequired[list[ConfigurationDict]]
    monitoring_configuration: NotRequired[SessionMonitoringConfigurationDict]
    session_idle_timeout_in_minutes: NotRequired[int]
    client_request_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
