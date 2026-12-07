from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailureDetails(SdkBaseModel):
    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """The reason for the step failure. In the case where the service cannot successfully determine the root cause of
    the failure, it returns "Unknown Error" as a reason."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The descriptive message including the error the Amazon EMR service has identified as the cause of step failure.
    This is text from an error log that describes the root cause of the failure."""

    log_file: Optional[str] = Field(default=UNSET, alias="LogFile")
    """The path to the log file where the step failure root cause was originally recorded."""


class FailureDetailsDict(TypedDict):
    reason: NotRequired[str]
    message: NotRequired[str]
    log_file: NotRequired[str]
