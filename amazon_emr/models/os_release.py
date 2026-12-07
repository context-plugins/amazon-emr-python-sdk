from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OsRelease(SdkBaseModel):
    label: Optional[str] = Field(default=UNSET, alias="Label")
    """The Amazon Linux release specified for a cluster in the RunJobFlow request. The format is as shown in Amazon
    Linux 2 Release Notes . For example, 2.0.20220218.1."""


class OsReleaseDict(TypedDict):
    label: NotRequired[str]
