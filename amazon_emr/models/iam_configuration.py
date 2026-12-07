from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamConfiguration(SdkBaseModel):
    system_role: Optional[str] = Field(default=UNSET, alias="systemRole")
    """The Amazon Resource Name (ARN) of the system role used by the security configuration."""


class IamConfigurationDict(TypedDict):
    system_role: NotRequired[str]
