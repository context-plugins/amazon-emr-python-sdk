from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .emr_serverless_session import EmrServerlessSession, EmrServerlessSessionDict


class GetSessionResponse(SdkBaseModel):
    session: EmrServerlessSession


class GetSessionResponseDict(TypedDict):
    session: EmrServerlessSessionDict
