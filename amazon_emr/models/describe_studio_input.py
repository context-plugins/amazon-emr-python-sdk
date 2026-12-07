from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeStudioInput(SdkBaseModel):
    studio_id: str = Field(alias="StudioId")
    """The Amazon EMR Studio ID."""


class DescribeStudioInputDict(TypedDict):
    studio_id: str
