from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.persistent_app_ui_type_list import PersistentAppUiTypeListOrStr
from .tag_model import TagModel, TagModelDict


class PersistentAppUiAmazonEmrOperationsApi(SdkBaseModel):
    persistent_app_ui_id: Optional[str] = Field(default=UNSET, alias="PersistentAppUIId")
    """The identifier for the persistent application user interface object."""

    persistent_app_ui_type_list: Optional[list[PersistentAppUiTypeListOrStr]] = Field(
        default=UNSET, alias="PersistentAppUITypeList"
    )
    """The type list for the persistent application user interface object. Valid values include SHS, YTS, or TEZ."""

    persistent_app_ui_status: Optional[str] = Field(default=UNSET, alias="PersistentAppUIStatus")
    """The status for the persistent application user interface object."""

    author_id: Optional[str] = Field(default=UNSET, alias="AuthorId")
    """The author ID for the persistent application user interface object."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The creation date and time for the persistent application user interface object."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The date and time the persistent application user interface object was last changed."""

    last_state_change_reason: Optional[str] = Field(default=UNSET, alias="LastStateChangeReason")
    """The reason the persistent application user interface object was last changed."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A collection of tags for the persistent application user interface object."""


class PersistentAppUiAmazonEmrOperationsApiDict(TypedDict):
    persistent_app_ui_id: NotRequired[str]
    persistent_app_ui_type_list: NotRequired[list[PersistentAppUiTypeListOrStr]]
    persistent_app_ui_status: NotRequired[str]
    author_id: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_state_change_reason: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
