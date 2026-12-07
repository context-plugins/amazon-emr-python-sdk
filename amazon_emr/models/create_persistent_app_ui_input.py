from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .emr_containers_config import EmrContainersConfig, EmrContainersConfigDict
from .enums.profiler_type import ProfilerTypeOrStr
from .tag_model import TagModel, TagModelDict


class CreatePersistentAppUiInput(SdkBaseModel):
    target_resource_arn: str = Field(alias="TargetResourceArn")
    """The unique Amazon Resource Name (ARN) of the target resource."""

    emr_containers_config: Optional[EmrContainersConfig] = Field(default=UNSET, alias="EMRContainersConfig")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Tags for the persistent application user interface."""

    x_referer: Optional[str] = Field(default=UNSET, alias="XReferer")
    """The cross reference for the persistent application user interface."""

    profiler_type: Optional[ProfilerTypeOrStr] = Field(default=UNSET, alias="ProfilerType")
    """The profiler type for the persistent application user interface."""


class CreatePersistentAppUiInputDict(TypedDict):
    target_resource_arn: str
    emr_containers_config: NotRequired[EmrContainersConfigDict]
    tags: NotRequired[list[TagModelDict]]
    x_referer: NotRequired[str]
    profiler_type: NotRequired[ProfilerTypeOrStr]
