from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmrContainersCredentials(SdkBaseModel):
    """Exactly one member is set."""

    token: Optional[str] = UNSET
    """The actual session token being returned."""


class EmrContainersCredentialsDict(TypedDict):
    token: NotRequired[str]
