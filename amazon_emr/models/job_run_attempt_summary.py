from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class JobRunAttemptSummary(SdkBaseModel):
    application_id: str = Field(alias="applicationId")
    """The ID of the application the job is running on."""

    id: str
    """The ID of the job run attempt."""

    name: Optional[str] = UNSET
    """The name of the job run attempt."""

    mode: Optional[str] = UNSET
    """The mode of the job run attempt."""

    arn: str
    """The Amazon Resource Name (ARN) of the job run."""

    created_by: str = Field(alias="createdBy")
    """The user who created the job run."""

    job_created_at: RFC3339DateTime = Field(alias="jobCreatedAt")
    """The date and time of when the job run was created."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time when the job run attempt was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The date and time of when the job run attempt was last updated."""

    execution_role: str = Field(alias="executionRole")
    """The Amazon Resource Name (ARN) of the execution role of the job run.."""

    state: str
    """The state of the job run attempt."""

    state_details: str = Field(alias="stateDetails")
    """The state details of the job run attempt."""

    release_label: str = Field(alias="releaseLabel")
    """The Amazon EMR release label of the job run attempt."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the job run, such as Spark or Hive."""

    attempt: Optional[int] = UNSET
    """The attempt number of the job run execution."""


class JobRunAttemptSummaryDict(TypedDict):
    application_id: str
    id: str
    name: NotRequired[str]
    mode: NotRequired[str]
    arn: str
    created_by: str
    job_created_at: RFC3339DateTime
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    execution_role: str
    state: str
    state_details: str
    release_label: str
    type_: NotRequired[str]
    attempt: NotRequired[int]
