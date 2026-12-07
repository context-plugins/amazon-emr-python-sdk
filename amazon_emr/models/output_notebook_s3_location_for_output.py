from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OutputNotebookS3LocationForOutput(SdkBaseModel):
    bucket: Optional[str] = Field(default=UNSET, alias="Bucket")
    """The Amazon S3 bucket that stores the notebook execution output."""

    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key to the Amazon S3 location that stores the notebook execution output."""


class OutputNotebookS3LocationForOutputDict(TypedDict):
    bucket: NotRequired[str]
    key: NotRequired[str]
