from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmrContainersConfiguration(SdkBaseModel):
    classification: str
    """The classification within a configuration."""

    properties: Optional[dict[str, str]] = UNSET
    """A set of properties specified within a configuration classification."""

    configurations: Optional[list[EmrContainersConfiguration]] = UNSET
    """A list of additional configurations to apply within a configuration object."""


class EmrContainersConfigurationDict(TypedDict):
    classification: str
    properties: NotRequired[dict[str, str]]
    configurations: NotRequired[list[EmrContainersConfigurationDict]]
