from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StepAdditionalInfo(SdkBaseModel):
    resource_manager_application_ids: Optional[list[str]] = Field(default=UNSET, alias="ResourceManagerApplicationIds")
    """The YARN application IDs associated with the step."""

    resource_manager: Optional[str] = Field(default=UNSET, alias="ResourceManager")
    """The address of the YARN resource manager that processed the step."""


class StepAdditionalInfoDict(TypedDict):
    resource_manager_application_ids: NotRequired[list[str]]
    resource_manager: NotRequired[str]
