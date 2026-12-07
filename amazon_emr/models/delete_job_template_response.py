from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteJobTemplateResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """This output contains the ID of the job template that was deleted."""


class DeleteJobTemplateResponseDict(TypedDict):
    id: NotRequired[str]
