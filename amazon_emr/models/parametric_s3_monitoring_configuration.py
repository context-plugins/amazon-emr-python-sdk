from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParametricS3MonitoringConfiguration(SdkBaseModel):
    log_uri: Optional[str] = Field(default=UNSET, alias="logUri")
    """Amazon S3 destination URI for log publishing."""


class ParametricS3MonitoringConfigurationDict(TypedDict):
    log_uri: NotRequired[str]
