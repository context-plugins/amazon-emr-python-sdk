from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_configuration import ImageConfiguration, ImageConfigurationDict


class WorkerTypeSpecification(SdkBaseModel):
    image_configuration: Optional[ImageConfiguration] = Field(default=UNSET, alias="imageConfiguration")


class WorkerTypeSpecificationDict(TypedDict):
    image_configuration: NotRequired[ImageConfigurationDict]
