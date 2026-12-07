from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .emr_serverless_configuration import EmrServerlessConfiguration, EmrServerlessConfigurationDict


class SessionConfigurationOverrides(SdkBaseModel):
    runtime_configuration: Optional[list[EmrServerlessConfiguration]] = Field(
        default=UNSET, alias="runtimeConfiguration"
    )
    """The runtime configuration for the session. Contains Spark configuration properties specified at session creation
    time."""


class SessionConfigurationOverridesDict(TypedDict):
    runtime_configuration: NotRequired[list[EmrServerlessConfigurationDict]]
