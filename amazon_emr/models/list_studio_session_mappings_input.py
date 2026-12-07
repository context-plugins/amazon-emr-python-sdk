from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.identity_type_list_studio_session_mappings_input import IdentityTypeListStudioSessionMappingsInputOrStr


class ListStudioSessionMappingsInput(SdkBaseModel):
    studio_id: Optional[str] = Field(default=UNSET, alias="StudioId")
    """The ID of the Amazon EMR Studio."""

    identity_type: Optional[IdentityTypeListStudioSessionMappingsInputOrStr] = Field(
        default=UNSET, alias="IdentityType"
    )
    """Specifies whether to return session mappings for users or groups. If not specified, the results include session
    mapping details for both users and groups."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """The pagination token that indicates the set of results to retrieve."""


class ListStudioSessionMappingsInputDict(TypedDict):
    studio_id: NotRequired[str]
    identity_type: NotRequired[IdentityTypeListStudioSessionMappingsInputOrStr]
    marker: NotRequired[str]
