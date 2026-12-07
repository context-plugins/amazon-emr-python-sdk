from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .emr_serverless_application import EmrServerlessApplication, EmrServerlessApplicationDict


class UpdateApplicationResponse(SdkBaseModel):
    application: EmrServerlessApplication


class UpdateApplicationResponseDict(TypedDict):
    application: EmrServerlessApplicationDict
