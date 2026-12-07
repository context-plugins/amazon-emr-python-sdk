from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribePersistentAppUiInput(SdkBaseModel):
    persistent_app_ui_id: str = Field(alias="PersistentAppUIId")
    """The identifier for the persistent application user interface."""


class DescribePersistentAppUiInputDict(TypedDict):
    persistent_app_ui_id: str
