from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RetryPolicyConfiguration(SdkBaseModel):
    max_attempts: int = Field(alias="maxAttempts")
    """The maximum number of attempts on the job's driver."""


class RetryPolicyConfigurationDict(TypedDict):
    max_attempts: int
