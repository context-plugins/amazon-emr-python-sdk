from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RetryPolicyExecution(SdkBaseModel):
    current_attempt_count: int = Field(alias="currentAttemptCount")
    """The current number of attempts made on the driver of the job."""


class RetryPolicyExecutionDict(TypedDict):
    current_attempt_count: int
