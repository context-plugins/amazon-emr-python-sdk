from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrometheusMonitoringConfiguration(SdkBaseModel):
    remote_write_url: Optional[str] = Field(default=UNSET, alias="remoteWriteUrl")
    """The remote write URL in the Amazon Managed Service for Prometheus workspace to send metrics to."""


class PrometheusMonitoringConfigurationDict(TypedDict):
    remote_write_url: NotRequired[str]
