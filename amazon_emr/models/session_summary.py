from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SessionSummary(SdkBaseModel):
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


class SessionSummaryDict(TypedDict):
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
