from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_configuration_input import ImageConfigurationInput, ImageConfigurationInputDict


class WorkerTypeSpecificationInput(SdkBaseModel):
    image_configuration: Optional[ImageConfigurationInput] = Field(default=UNSET, alias="imageConfiguration")


class WorkerTypeSpecificationInputDict(TypedDict):
    image_configuration: NotRequired[ImageConfigurationInputDict]
