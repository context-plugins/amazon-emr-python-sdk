from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .persistent_app_ui_amazon_emr_operations_api import (
    PersistentAppUiAmazonEmrOperationsApi,
    PersistentAppUiAmazonEmrOperationsApiDict,
)


class DescribePersistentAppUiOutput(SdkBaseModel):
    persistent_app_ui: Optional[PersistentAppUiAmazonEmrOperationsApi] = Field(default=UNSET, alias="PersistentAppUI")


class DescribePersistentAppUiOutputDict(TypedDict):
    persistent_app_ui: NotRequired[PersistentAppUiAmazonEmrOperationsApiDict]
