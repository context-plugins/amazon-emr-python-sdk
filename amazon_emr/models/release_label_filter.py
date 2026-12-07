from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReleaseLabelFilter(SdkBaseModel):
    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """Optional release label version prefix filter. For example, emr-5."""

    application: Optional[str] = Field(default=UNSET, alias="Application")
    """Optional release label application filter. For example, spark@2.1.0."""


class ReleaseLabelFilterDict(TypedDict):
    prefix: NotRequired[str]
    application: NotRequired[str]
