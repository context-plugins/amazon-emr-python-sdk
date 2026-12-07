from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .emr_serverless_application import EmrServerlessApplication, EmrServerlessApplicationDict


class GetApplicationResponse(SdkBaseModel):
    application: EmrServerlessApplication


class GetApplicationResponseDict(TypedDict):
    application: EmrServerlessApplicationDict
