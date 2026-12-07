from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmrContainersConfig(SdkBaseModel):
    job_run_id: Optional[str] = Field(default=UNSET, alias="JobRunId")
    """The Job run ID for the container configuration."""


class EmrContainersConfigDict(TypedDict):
    job_run_id: NotRequired[str]
