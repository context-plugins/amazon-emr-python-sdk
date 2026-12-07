from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .username_password import UsernamePassword, UsernamePasswordDict


class Credentials(SdkBaseModel):
    """Exactly one member is set."""

    username_password: Optional[UsernamePassword] = Field(default=UNSET, alias="UsernamePassword")


class CredentialsDict(TypedDict):
    username_password: NotRequired[UsernamePasswordDict]
