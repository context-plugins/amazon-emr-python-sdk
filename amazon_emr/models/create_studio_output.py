from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateStudioOutput(SdkBaseModel):
    studio_id: Optional[str] = Field(default=UNSET, alias="StudioId")
    """The ID of the Amazon EMR Studio."""

    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The unique Studio access URL."""


class CreateStudioOutputDict(TypedDict):
    studio_id: NotRequired[str]
    url: NotRequired[str]
