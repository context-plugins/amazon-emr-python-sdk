from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContainerLogRotationConfiguration(SdkBaseModel):
    rotation_size: str = Field(alias="rotationSize")
    """The file size at which to rotate logs. Minimum of 2KB, Maximum of 2GB."""

    max_files_to_keep: int = Field(alias="maxFilesToKeep")
    """The number of files to keep in container after rotation."""


class ContainerLogRotationConfigurationDict(TypedDict):
    rotation_size: str
    max_files_to_keep: int
