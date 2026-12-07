from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobLevelCostAllocationConfiguration(SdkBaseModel):
    enabled: Optional[bool] = UNSET
    """Enables job level cost allocation for the application."""


class JobLevelCostAllocationConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
