from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetOnClusterAppUiPresignedUrlOutput(SdkBaseModel):
    presigned_url_ready: Optional[bool] = Field(default=UNSET, alias="PresignedURLReady")
    """Used to determine if the presigned URL is ready."""

    presigned_url: Optional[str] = Field(default=UNSET, alias="PresignedURL")
    """The cluster's generated presigned URL."""


class GetOnClusterAppUiPresignedUrlOutputDict(TypedDict):
    presigned_url_ready: NotRequired[bool]
    presigned_url: NotRequired[str]
