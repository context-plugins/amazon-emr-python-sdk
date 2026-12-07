from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Configuration(SdkBaseModel):
    classification: Optional[str] = Field(default=UNSET, alias="Classification")
    """The classification within a configuration."""

    configurations: Optional[list[Configuration]] = Field(default=UNSET, alias="Configurations")
    """A list of additional configurations to apply within a configuration object."""

    properties: Optional[dict[str, str]] = Field(default=UNSET, alias="Properties")
    """A set of properties specified within a configuration classification."""


class ConfigurationDict(TypedDict):
    classification: NotRequired[str]
    configurations: NotRequired[list[ConfigurationDict]]
    properties: NotRequired[dict[str, str]]
