from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bootstrap_action_config import BootstrapActionConfig, BootstrapActionConfigDict


class BootstrapActionDetail(SdkBaseModel):
    bootstrap_action_config: Optional[BootstrapActionConfig] = Field(default=UNSET, alias="BootstrapActionConfig")


class BootstrapActionDetailDict(TypedDict):
    bootstrap_action_config: NotRequired[BootstrapActionConfigDict]
