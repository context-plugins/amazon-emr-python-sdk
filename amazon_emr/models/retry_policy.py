from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetryPolicy(SdkBaseModel):
    max_attempts: Optional[int] = Field(default=UNSET, alias="maxAttempts")
    """Maximum number of attempts for the job run. This parameter is only applicable for BATCH mode."""

    max_failed_attempts_per_hour: Optional[int] = Field(default=UNSET, alias="maxFailedAttemptsPerHour")
    """Maximum number of failed attempts per hour. This [arameter is only applicable for STREAMING mode."""


class RetryPolicyDict(TypedDict):
    max_attempts: NotRequired[int]
    max_failed_attempts_per_hour: NotRequired[int]
