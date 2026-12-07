from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InteractiveConfiguration(SdkBaseModel):
    studio_enabled: Optional[bool] = Field(default=UNSET, alias="studioEnabled")
    """Enables you to connect an application to Amazon EMR Studio to run interactive workloads in a notebook."""

    livy_endpoint_enabled: Optional[bool] = Field(default=UNSET, alias="livyEndpointEnabled")
    """Enables an Apache Livy endpoint that you can connect to and run interactive jobs."""

    session_enabled: Optional[bool] = Field(default=UNSET, alias="sessionEnabled")
    """Enables interactive sessions on the application. When set to true, you can start interactive sessions using the
    StartSession operation."""


class InteractiveConfigurationDict(TypedDict):
    studio_enabled: NotRequired[bool]
    livy_endpoint_enabled: NotRequired[bool]
    session_enabled: NotRequired[bool]
