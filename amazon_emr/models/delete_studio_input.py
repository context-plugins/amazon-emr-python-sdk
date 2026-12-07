from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteStudioInput(SdkBaseModel):
    studio_id: str = Field(alias="StudioId")
    """The ID of the Amazon EMR Studio."""


class DeleteStudioInputDict(TypedDict):
    studio_id: str
