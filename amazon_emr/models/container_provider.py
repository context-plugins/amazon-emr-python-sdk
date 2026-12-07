from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_info import ContainerInfo, ContainerInfoDict


class ContainerProvider(SdkBaseModel):
    type_: Literal["EKS"] = Field(default="EKS", alias="type")
    """The type of the container provider. Amazon EKS is the only supported type as of now."""

    id: str
    """The ID of the container cluster."""

    info: Optional[ContainerInfo] = UNSET
    """Exactly one member is set."""


class ContainerProviderDict(TypedDict):
    type_: Literal["EKS"]
    id: str
    info: NotRequired[ContainerInfoDict]
