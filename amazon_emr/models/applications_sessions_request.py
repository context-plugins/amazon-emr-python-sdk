from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_configuration_overrides import SessionConfigurationOverrides, SessionConfigurationOverridesDict


class ApplicationsSessionsRequest(SdkBaseModel):
    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a
    request that completed successfully using the same client token, the server returns the successful response without
    performing the operation again."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The execution role ARN for the session. Amazon EMR Serverless uses this role to access Amazon Web Services
    resources on your behalf during session execution."""

    configuration_overrides: Optional[SessionConfigurationOverrides] = Field(
        default=UNSET, alias="configurationOverrides"
    )
    tags: Optional[dict[str, str]] = UNSET
    """The tags to assign to the session."""

    idle_timeout_minutes: Optional[int] = Field(default=UNSET, alias="idleTimeoutMinutes")
    """The idle timeout in minutes for the session. After the session remains idle for this duration, Amazon EMR
    Serverless automatically terminates it."""

    name: Optional[str] = UNSET
    """The optional name for the session."""


class ApplicationsSessionsRequestDict(TypedDict):
    client_token: str
    execution_role_arn: str
    configuration_overrides: NotRequired[SessionConfigurationOverridesDict]
    tags: NotRequired[dict[str, str]]
    idle_timeout_minutes: NotRequired[int]
    name: NotRequired[str]
