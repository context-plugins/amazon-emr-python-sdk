from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .eks_info import EksInfo, EksInfoDict


class ContainerInfo(SdkBaseModel):
    """Exactly one member is set."""

    eks_info: Optional[EksInfo] = Field(default=UNSET, alias="eksInfo")


class ContainerInfoDict(TypedDict):
    eks_info: NotRequired[EksInfoDict]
