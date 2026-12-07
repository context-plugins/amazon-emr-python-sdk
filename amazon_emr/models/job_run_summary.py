from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class JobRunSummary(SdkBaseModel):
    application_id: str = Field(alias="applicationId")
    """The ID of the application the job is running on."""

    id: str
    """The ID of the job run."""

    name: Optional[str] = UNSET
    """The optional job run name. This doesn't have to be unique."""

    mode: Optional[str] = UNSET
    """The mode of the job run."""

    arn: str
    """The ARN of the job run."""

    created_by: str = Field(alias="createdBy")
    """The user who created the job run."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time when the job run was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The date and time when the job run was last updated."""

    execution_role: str = Field(alias="executionRole")
    """The execution role ARN of the job run."""

    state: str
    """The state of the job run."""

    state_details: str = Field(alias="stateDetails")
    """The state details of the job run."""

    release_label: str = Field(alias="releaseLabel")
    """The Amazon EMR release associated with the application your job is running on."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of job run, such as Spark or Hive."""

    attempt: Optional[int] = UNSET
    """The attempt number of the job run execution."""

    attempt_created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="attemptCreatedAt")
    """The date and time of when the job run attempt was created."""

    attempt_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="attemptUpdatedAt")
    """The date and time of when the job run attempt was last updated."""


class JobRunSummaryDict(TypedDict):
    application_id: str
    id: str
    name: NotRequired[str]
    mode: NotRequired[str]
    arn: str
    created_by: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    execution_role: str
    state: str
    state_details: str
    release_label: str
    type_: NotRequired[str]
    attempt: NotRequired[int]
    attempt_created_at: NotRequired[RFC3339DateTime]
    attempt_updated_at: NotRequired[RFC3339DateTime]
