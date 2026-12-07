from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .command import Command, CommandDict


class ListBootstrapActionsOutput(SdkBaseModel):
    bootstrap_actions: Optional[list[Command]] = Field(default=UNSET, alias="BootstrapActions")
    """The bootstrap actions associated with the cluster."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the next set of results to retrieve."""


class ListBootstrapActionsOutputDict(TypedDict):
    bootstrap_actions: NotRequired[list[CommandDict]]
    marker: NotRequired[str]
