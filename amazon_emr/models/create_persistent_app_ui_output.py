from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePersistentAppUiOutput(SdkBaseModel):
    persistent_app_ui_id: Optional[str] = Field(default=UNSET, alias="PersistentAppUIId")
    """The persistent application user interface identifier."""

    runtime_role_enabled_cluster: Optional[bool] = Field(default=UNSET, alias="RuntimeRoleEnabledCluster")
    """Represents if the EMR on EC2 cluster that the persisent application user interface is created for is a runtime
    role enabled cluster or not."""


class CreatePersistentAppUiOutputDict(TypedDict):
    persistent_app_ui_id: NotRequired[str]
    runtime_role_enabled_cluster: NotRequired[bool]
