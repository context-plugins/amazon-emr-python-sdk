from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .script_bootstrap_action_config import ScriptBootstrapActionConfig, ScriptBootstrapActionConfigDict


class BootstrapActionConfig(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the bootstrap action."""

    script_bootstrap_action: ScriptBootstrapActionConfig = Field(alias="ScriptBootstrapAction")


class BootstrapActionConfigDict(TypedDict):
    name: str
    script_bootstrap_action: ScriptBootstrapActionConfigDict
