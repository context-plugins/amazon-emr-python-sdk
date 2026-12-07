from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .studio import Studio, StudioDict


class DescribeStudioOutput(SdkBaseModel):
    studio: Optional[Studio] = Field(default=UNSET, alias="Studio")


class DescribeStudioOutputDict(TypedDict):
    studio: NotRequired[StudioDict]
