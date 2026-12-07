from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_configuration import SecurityConfiguration, SecurityConfigurationDict


class DescribeSecurityConfigurationResponse(SdkBaseModel):
    security_configuration: Optional[SecurityConfiguration] = Field(default=UNSET, alias="securityConfiguration")


class DescribeSecurityConfigurationResponseDict(TypedDict):
    security_configuration: NotRequired[SecurityConfigurationDict]
