from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .os_release import OsRelease, OsReleaseDict
from .simplified_application import SimplifiedApplication, SimplifiedApplicationDict


class DescribeReleaseLabelOutput(SdkBaseModel):
    release_label: Optional[str] = Field(default=UNSET, alias="ReleaseLabel")
    """The target release label described in the response."""

    applications: Optional[list[SimplifiedApplication]] = Field(default=UNSET, alias="Applications")
    """The list of applications available for the target release label. Name is the name of the application. Version is
    the concise version of the application."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token. Reserved for future use. Currently set to null."""

    available_os_releases: Optional[list[OsRelease]] = Field(default=UNSET, alias="AvailableOSReleases")
    """The list of available Amazon Linux release versions for an Amazon EMR release. Contains a Label field that is
    formatted as shown in Amazon Linux 2 Release Notes . For example, 2.0.20220218.1."""


class DescribeReleaseLabelOutputDict(TypedDict):
    release_label: NotRequired[str]
    applications: NotRequired[list[SimplifiedApplicationDict]]
    next_token: NotRequired[str]
    available_os_releases: NotRequired[list[OsReleaseDict]]
