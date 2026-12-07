from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ApplicationSummary(SdkBaseModel):
    id: str
    """The ID of the application."""

    name: Optional[str] = UNSET
    """The name of the application."""

    arn: str
    """The ARN of the application."""

    release_label: str = Field(alias="releaseLabel")
    """The Amazon EMR release associated with the application."""

    type_: str = Field(alias="type")
    """The type of application, such as Spark or Hive."""

    state: str
    """The state of the application."""

    state_details: Optional[str] = Field(default=UNSET, alias="stateDetails")
    """The state details of the application."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time when the application was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The date and time when the application was last updated."""

    architecture: Optional[str] = UNSET
    """The CPU architecture of an application."""


class ApplicationSummaryDict(TypedDict):
    id: str
    name: NotRequired[str]
    arn: str
    release_label: str
    type_: str
    state: str
    state_details: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    architecture: NotRequired[str]
