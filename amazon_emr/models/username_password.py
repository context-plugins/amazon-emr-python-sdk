from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UsernamePassword(SdkBaseModel):
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The username associated with the temporary credentials that you use to connect to cluster endpoints."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """The password associated with the temporary credentials that you use to connect to cluster endpoints."""


class UsernamePasswordDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
