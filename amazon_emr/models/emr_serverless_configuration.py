from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmrServerlessConfiguration(SdkBaseModel):
    classification: str
    """The classification within a configuration."""

    properties: Optional[dict[str, str]] = UNSET
    """A set of properties specified within a configuration classification."""

    configurations: Optional[list[EmrServerlessConfiguration]] = UNSET
    """A list of additional configurations to apply within a configuration object."""


class EmrServerlessConfigurationDict(TypedDict):
    classification: str
    properties: NotRequired[dict[str, str]]
    configurations: NotRequired[list[EmrServerlessConfigurationDict]]
