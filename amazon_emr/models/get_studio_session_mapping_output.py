from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_mapping_detail import SessionMappingDetail, SessionMappingDetailDict


class GetStudioSessionMappingOutput(SdkBaseModel):
    session_mapping: Optional[SessionMappingDetail] = Field(default=UNSET, alias="SessionMapping")


class GetStudioSessionMappingOutputDict(TypedDict):
    session_mapping: NotRequired[SessionMappingDetailDict]
