from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """A user-defined key, which is the minimum required information for a valid tag. For more information, see Tag."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """A user-defined value, which is optional in a tag. For more information, see Tag Clusters."""


class TagModelDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
